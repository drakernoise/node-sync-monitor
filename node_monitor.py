"""
Hive Engine / Blurt Node Sync Monitor
A universal tool to monitor blockchain node synchronization status

Author: Community Tool
License: MIT
Repository: https://github.com/yourusername/node-sync-monitor
"""

import requests
import time
import argparse
import sys
from datetime import datetime
import json
import os

# Configuration file support
CONFIG_FILE = "node_monitor_config.json"

# Translations
TRANSLATIONS = {
    'en': {
        'title': 'NODE SYNC MONITOR',
        'timestamp': 'Timestamp',
        'chain': 'Chain',
        'local_node': 'Local Node',
        'public_node': 'Public Node',
        'difference': 'Difference',
        'progress': 'Progress',
        'status': 'Status',
        'velocity': 'Velocity',
        'eta': 'ETA to sync',
        'catching_up': 'CATCHING UP',
        'falling_behind': 'FALLING BEHIND',
        'blocks': 'blocks',
        'synchronized': 'synchronized',
        'measurements': 'Measurements',
        'monitoring_since': 'Monitoring since',
        'next_update': 'Next update in',
        'ctrl_c_stop': 'Press Ctrl+C to stop',
        'stopped': 'Monitoring stopped by user',
        'session_summary': 'SESSION SUMMARY',
        'duration': 'Duration',
        'avg_speed': 'Average speed',
        'warning_behind': 'Warning: Node fell behind by',
        'error_local_offline': 'Local node is OFFLINE',
        'error_public_offline': 'Public node is OFFLINE',
        'tried': 'Tried',
        'starting_monitor': 'Starting continuous monitoring (interval: {interval}s)',
        'synced': 'SYNCED',
        'almost_synced': 'ALMOST SYNCED',
        'syncing': 'SYNCING',
        'far_behind': 'FAR BEHIND',
        'finding_node': 'Finding best public node...'
    },
    'es': {
        'title': 'MONITOR DE SINCRONIZACION DE NODO',
        'timestamp': 'Fecha/Hora',
        'chain': 'Cadena',
        'local_node': 'Nodo Local',
        'public_node': 'Nodo Publico',
        'difference': 'Diferencia',
        'progress': 'Progreso',
        'status': 'Estado',
        'velocity': 'Velocidad',
        'eta': 'Tiempo estimado',
        'catching_up': 'ADELANTANDO',
        'falling_behind': 'RETRASANDOSE',
        'blocks': 'bloques',
        'synchronized': 'sincronizado',
        'measurements': 'Mediciones',
        'monitoring_since': 'Monitoreando desde',
        'next_update': 'Proxima actualizacion en',
        'ctrl_c_stop': 'Presiona Ctrl+C para detener',
        'stopped': 'Monitoreo detenido por el usuario',
        'session_summary': 'RESUMEN DE SESION',
        'duration': 'Duracion',
        'avg_speed': 'Velocidad promedio',
        'warning_behind': 'Advertencia: El nodo se retraso',
        'error_local_offline': 'El nodo local esta DESCONECTADO',
        'error_public_offline': 'El nodo publico esta DESCONECTADO',
        'tried': 'Intento',
        'starting_monitor': 'Iniciando monitoreo continuo (intervalo: {interval}s)',
        'synced': 'SINCRONIZADO',
        'almost_synced': 'CASI SINCRONIZADO',
        'syncing': 'SINCRONIZANDO',
        'far_behind': 'MUY ATRASADO',
        'finding_node': 'Buscando el mejor nodo publico...'
    }
}

DEFAULT_CONFIG = {
    "hive-engine": {
        "local_rpc": "http://localhost:5000",
        "public_rpc": "https://api.hive-engine.com/rpc",
        "nodes": "nodes_hive_engine.json",  # Reference to external file
        "method": "blockchain.getLatestBlockInfo",
        "block_key": "result.blockNumber"
    },
    "blurt": {
        "local_rpc": "http://localhost:8090",
        "public_rpc": "https://rpc.blurt.world",
        "nodes": "nodes_blurt.json",
        "method": "condenser_api.get_dynamic_global_properties",
        "block_key": "result.head_block_number"
    }
}

class NodeMonitor:
    def __init__(self, chain="hive-engine", local_url=None, public_url=None, interval=60, language='en'):
        self.chain = chain
        self.interval = interval
        self.history = []
        self.lang = language
        self.t = TRANSLATIONS.get(language, TRANSLATIONS['en'])
        
        # Load or create config
        self.config = self.load_config()
        
        # Override with command line args if provided
        chain_config = self.config.get(chain, DEFAULT_CONFIG[chain])
        self.local_url = local_url or chain_config["local_rpc"]
        
        # Determine public nodes list
        if public_url:
            self.public_nodes = [public_url]
        else:
            padding_nodes = chain_config.get("nodes", [chain_config["public_rpc"]])
            self.public_nodes = self.load_nodes_dynamically(padding_nodes)
            
        self.active_public_node = self.public_nodes[0]
        self.method = chain_config["method"]
        self.block_key = chain_config["block_key"]
        
    def load_nodes_dynamically(self, nodes_source):
        """Load nodes from a list, file path, or URL"""
        if isinstance(nodes_source, list):
            return nodes_source
            
        if isinstance(nodes_source, str):
            # Check if it's a URL
            if nodes_source.startswith("http"):
                try:
                    print(f"Downloading nodes from {nodes_source}...")
                    response = requests.get(nodes_source, timeout=10)
                    if response.status_code == 200:
                        return response.json()
                except Exception as e:
                    print(f"[WARN] Failed to load nodes from URL: {e}")
            
            # Check if it's a local file
            elif os.path.exists(nodes_source):
                try:
                    with open(nodes_source, 'r') as f:
                        return json.load(f)
                except Exception as e:
                     print(f"[WARN] Failed to load nodes from file: {e}")
        
        # Fallback
        return [self.config.get(self.chain, {}).get("public_rpc", "http://localhost")]
        
    def get_best_public_node(self):
        """Find the working public node"""
        print(f"\n{self.t.get('finding_node', 'Finding best public node...')}")
        
        for node in self.public_nodes:
            block = self.get_block_number(node)
            if block is not None:
                print(f"[OK] {node}: {block:,}")
                self.active_public_node = node
                return node
            print(f"[ERROR] {node}: ERROR")
            
        return None
        
    def load_config(self):
        """Load configuration from file or create default"""
        if os.path.exists(CONFIG_FILE):
            try:
                with open(CONFIG_FILE, 'r') as f:
                    return json.load(f)
            except:
                pass
        
        # Create default config file
        with open(CONFIG_FILE, 'w') as f:
            json.dump(DEFAULT_CONFIG, f, indent=2)
        
        return DEFAULT_CONFIG
    
    def get_block_number(self, url):
        """Get current block number from a node"""
        try:
            payload = {
                "jsonrpc": "2.0",
                "method": self.method,
                "params": {},
                "id": 1
            }
            
            response = requests.post(url, json=payload, timeout=5)
            data = response.json()
            
            # Navigate nested keys (e.g., "result.blockNumber")
            keys = self.block_key.split('.')
            value = data
            for key in keys:
                value = value.get(key, 0)
            
            return int(value) if value else 0
            
        except Exception as e:
            return None
    
    def check_sync(self):
        """Check synchronization status"""
        timestamp = datetime.now()
        
        local_block = self.get_block_number(self.local_url)
        
        # Try active public node, failover if needed
        public_block = self.get_block_number(self.active_public_node)
        
        if public_block is None:
            # Try to find a new working node
            new_node = self.get_best_public_node()
            if new_node:
                public_block = self.get_block_number(new_node)
        
        if local_block is None:
            return {
                'timestamp': timestamp,
                'local_block': None,
                'public_block': public_block,
                'diff': None,
                'status': 'LOCAL_OFFLINE',
                'sync_pct': 0
            }
        
        if public_block is None:
            return {
                'timestamp': timestamp,
                'local_block': local_block,
                'public_block': None,
                'diff': None,
                'status': 'PUBLIC_OFFLINE',
                'sync_pct': 0
            }
        
        diff = public_block - local_block
        sync_pct = (local_block / public_block * 100) if public_block > 0 else 0
        
        # Determine status
        if diff < 10:
            status = 'SYNCED'
        elif diff < 100:
            status = 'ALMOST_SYNCED'
        elif diff < 10000:
            status = 'SYNCING'
        else:
            status = 'FAR_BEHIND'
        
        result = {
            'timestamp': timestamp,
            'local_block': local_block,
            'public_block': public_block,
            'diff': diff,
            'status': status,
            'sync_pct': sync_pct
        }
        
        # Add to history
        self.history.append(result)
        
        # Calculate velocity if we have history
        if len(self.history) >= 2:
            prev = self.history[-2]
            time_delta = (result['timestamp'] - prev['timestamp']).total_seconds()
            
            if time_delta > 0 and prev['diff'] is not None and result['diff'] is not None:
                block_delta = prev['diff'] - result['diff']  # Positive if catching up
                result['velocity'] = block_delta / time_delta  # blocks per second
                result['catching_up'] = block_delta > 0
                
                # Estimate time to sync
                if result['catching_up'] and result['velocity'] > 0:
                    seconds_to_sync = result['diff'] / result['velocity']
                    result['eta_seconds'] = seconds_to_sync
                else:
                    result['eta_seconds'] = None
        
        return result
    
    def format_time(self, seconds):
        """Format seconds into human readable time"""
        if seconds is None:
            return "N/A"
        
        if seconds < 60:
            return f"{seconds:.0f}s"
        elif seconds < 3600:
            return f"{seconds/60:.1f}m"
        elif seconds < 86400:
            return f"{seconds/3600:.1f}h"
        else:
            return f"{seconds/86400:.1f}d"
    
    def print_status(self, result, clear_screen=True):
        """Print formatted status"""
        if clear_screen and sys.platform != 'win32':
            os.system('clear')
        elif clear_screen and sys.platform == 'win32':
            os.system('cls')
        
        print("\n" + "="*70)
        print(f"  {self.chain.upper()} {self.t['title']}")
        print("="*70)
        print(f"\n{self.t['timestamp']}: {result['timestamp'].strftime('%Y-%m-%d %H:%M:%S')}")
        print(f"{self.t['chain']}: {self.chain}")
        
        if result['local_block'] is None:
            print(f"\n[ERROR] {self.t['error_local_offline']}")
            print(f"  {self.t['tried']}: {self.local_url}")
            return
        
        if result['public_block'] is None:
            print(f"\n[ERROR] {self.t['error_public_offline']}")
            print(f"  {self.t['tried']}: {self.active_public_node}")
            return
        
        print(f"\n{self.t['local_node']}:  {result['local_block']:,} {self.t['blocks']}")
        print(f"{self.t['public_node']}: {result['public_block']:,} {self.t['blocks']}")
        
        print("\n" + "-"*70)
        print(f"{self.t['difference']}:  {result['diff']:,} {self.t['blocks']}")
        print(f"{self.t['progress']}:    {result['sync_pct']:.4f}% {self.t['synchronized']}")
        
        # Status indicator
        status_emoji = {
            'SYNCED': '[OK]',
            'ALMOST_SYNCED': '[~]',
            'SYNCING': '[>>]',
            'FAR_BEHIND': '[!!]'
        }
        status_text = {
            'SYNCED': self.t['synced'],
            'ALMOST_SYNCED': self.t['almost_synced'],
            'SYNCING': self.t['syncing'],
            'FAR_BEHIND': self.t['far_behind']
        }
        print(f"{self.t['status']}:      {status_emoji.get(result['status'], '[?]')} {status_text.get(result['status'], result['status'])}")
        
        # Velocity and ETA
        if 'velocity' in result:
            vel = result['velocity']
            catching_up = result.get('catching_up', False)
            
            print("\n" + "-"*70)
            if catching_up:
                print(f"{self.t['velocity']}:    +{vel*60:.1f} {self.t['blocks']}/min ({self.t['catching_up']})")
                if result.get('eta_seconds'):
                    print(f"{self.t['eta']}: {self.format_time(result['eta_seconds'])}")
            else:
                print(f"{self.t['velocity']}:    {vel*60:.1f} {self.t['blocks']}/min ({self.t['falling_behind']})")
        
        print("\n" + "="*70)
        
        if len(self.history) > 1:
            print(f"\n{self.t['measurements']}: {len(self.history)}")
            print(f"{self.t['monitoring_since']}: {self.history[0]['timestamp'].strftime('%H:%M:%S')}")
    
    def run_once(self):
        """Run a single check and print result"""
        result = self.check_sync()
        self.print_status(result, clear_screen=False)
    
    def run_continuous(self):
        """Run continuous monitoring with countdown"""
        print(f"\n{self.t['starting_monitor'].format(interval=self.interval)}")
        print(f"{self.t['ctrl_c_stop']}\n")
        
        try:
            # Initial check to find a working node immediately
            if self.get_block_number(self.active_public_node) is None:
                self.get_best_public_node()

            while True:
                # 1. Perform Sync Check
                result = self.check_sync()
                
                # 2. Clear Screen and Update Display (Dashboard Style)
                if sys.platform != 'win32':
                    os.system('clear')
                else:
                    os.system('cls')
                
                self.print_status(result, clear_screen=False)
                
                # 3. Countdown Timer
                # We wait self.interval seconds, updating the line every second
                for remaining in range(self.interval, 0, -1):
                    # \r moves cursor to start of line, end='' prevents new line
                    sys.stdout.write(f"\r{self.t['next_update']} {remaining}s...   ")
                    sys.stdout.flush()
                    time.sleep(1)
                
                # Clear the countdown line before next update
                sys.stdout.write("\r" + " " * 40 + "\r")
                sys.stdout.flush()
                
        except KeyboardInterrupt:
            print(f"\n\n{self.t['stopped']}")
            self.print_summary()
    
    def print_summary(self):
        """Print summary of monitoring session"""
        if len(self.history) < 2:
            return
        
        print("\n" + "="*70)
        print(f"  {self.t['session_summary']}")
        print("="*70)
        
        first = self.history[0]
        last = self.history[-1]
        
        duration = (last['timestamp'] - first['timestamp']).total_seconds()
        
        print(f"\n{self.t['duration']}: {self.format_time(duration)}")
        print(f"{self.t['measurements']}: {len(self.history)}")
        
        if first['diff'] and last['diff']:
            progress = first['diff'] - last['diff']
            print(f"\n{self.t['progress']}: {progress:,} {self.t['blocks']}")
            
            if progress > 0:
                print(f"{self.t['avg_speed']}: {progress/duration*60:.1f} {self.t['blocks']}/min")
            else:
                print(f"{self.t['warning_behind']} {abs(progress):,} {self.t['blocks']}")
        
        print()

def main():
    parser = argparse.ArgumentParser(
        description='Monitor blockchain node synchronization status',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Single check for Hive Engine
  python node_monitor.py
  
  # Continuous monitoring for Hive Engine (every 60s)
  python node_monitor.py --continuous
  
  # Monitor Blurt node
  python node_monitor.py --chain blurt --continuous
  
  # Spanish language
  python node_monitor.py --lang es --continuous
  
  # Custom interval (every 30 seconds)
  python node_monitor.py --continuous --interval 30
  
  # Custom local node URL
  python node_monitor.py --local http://localhost:8090
        """
    )
    
    parser.add_argument('--chain', 
                       choices=['hive-engine', 'blurt'],
                       default='hive-engine',
                       help='Blockchain to monitor (default: hive-engine)')
    
    parser.add_argument('--local',
                       help='Local node RPC URL (default: from config)')
    
    parser.add_argument('--public',
                       help='Public node RPC URL (default: from config)')
    
    parser.add_argument('--continuous', '-c',
                       action='store_true',
                       help='Run continuous monitoring')
    
    parser.add_argument('--interval', '-i',
                       type=int,
                       default=60,
                       help='Update interval in seconds (default: 60)')
    
    parser.add_argument('--lang', '-l',
                       choices=['en', 'es'],
                       default='en',
                       help='Language / Idioma (default: en)')
    
    args = parser.parse_args()
    
    monitor = NodeMonitor(
        chain=args.chain,
        local_url=args.local,
        public_url=args.public,
        interval=args.interval,
        language=args.lang
    )
    
    if args.continuous:
        monitor.run_continuous()
    else:
        monitor.run_once()

if __name__ == "__main__":
    main()
