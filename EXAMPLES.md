# Usage Examples

## Basic Usage

### Single Check
```bash
python node_monitor.py
```

Output:
```
======================================================================
  HIVE-ENGINE NODE SYNC MONITOR
======================================================================

Timestamp: 2025-12-21 18:05:30
Chain: hive-engine

Local Node:  55,223,450 blocks
Public Node: 55,230,520 blocks

----------------------------------------------------------------------
Difference:  7,070 blocks
Progress:    99.9872% synchronized
Status:      [>>] SYNCING

======================================================================
```

### Continuous Monitoring
```bash
python node_monitor.py --continuous --interval 60
```

After a few measurements, you'll see:
```
======================================================================
  HIVE-ENGINE NODE SYNC MONITOR
======================================================================

Timestamp: 2025-12-21 18:10:30
Chain: hive-engine

Local Node:  55,226,200 blocks
Public Node: 55,230,800 blocks

----------------------------------------------------------------------
Difference:  4,600 blocks
Progress:    99.9917% synchronized
Status:      [>>] SYNCING

----------------------------------------------------------------------
Velocity:    +45.2 blocks/min (CATCHING UP)
ETA to sync: 1.7h

======================================================================

Measurements: 5
Monitoring since: 18:05:30
```

## Language Examples

### Spanish Interface
```bash
python node_monitor.py --lang es
```

Output:
```
======================================================================
  HIVE-ENGINE MONITOR DE SINCRONIZACION DE NODO
======================================================================

Fecha/Hora: 2025-12-21 18:05:30
Cadena: hive-engine

Nodo Local:  55,223,450 bloques
Nodo Publico: 55,230,520 bloques

----------------------------------------------------------------------
Diferencia:  7,070 bloques
Progreso:    99.9872% sincronizado
Estado:      [>>] SINCRONIZANDO

======================================================================
```

## Blockchain Examples

### Monitoring Blurt
```bash
python node_monitor.py --chain blurt --continuous
```

### Custom RPC Endpoints
```bash
python node_monitor.py --local http://localhost:8090 --public https://rpc.blurt.world
```

## Advanced Usage

### Fast Updates (every 15 seconds)
```bash
python node_monitor.py --continuous --interval 15
```

### Monitoring Multiple Nodes

Create different config files and run multiple instances:

**Terminal 1 (Hive Engine):**
```bash
python node_monitor.py --continuous --lang en
```

**Terminal 2 (Blurt):**
```bash
python node_monitor.py --chain blurt --continuous --lang es
```

## Status Indicators

- `[OK] SYNCED` - Less than 10 blocks behind
- `[~] ALMOST SYNCED` - Less than 100 blocks behind
- `[>>] SYNCING` - Less than 10,000 blocks behind
- `[!!] FAR BEHIND` - More than 10,000 blocks behind

## Velocity Indicators

- `CATCHING UP` - Your node is gaining on the network
- `FALLING BEHIND` - Your node is falling further behind

## Exit Codes

- `0` - Success
- `1` - Error (connection failed, invalid arguments, etc.)

## Tips

1. **First run**: Do a single check first to verify connectivity
2. **Continuous mode**: Use `--interval 60` or higher to avoid excessive API calls
3. **Session summary**: Press `Ctrl+C` to stop and see a summary
4. **Multiple chains**: Run separate instances for each blockchain
5. **Custom config**: Edit `node_monitor_config.json` for persistent settings

## Troubleshooting

### "Local node is OFFLINE"
- Check if your node is running
- Verify the port number
- Check Docker/service status

### "Public node is OFFLINE"
- The public RPC might be down
- Try a different public node in config
- Check your internet connection

### Slow updates
- Increase `--interval` value
- Check network latency
- Verify node performance
