# Blockchain Node Sync Monitor

[English](#english) | [Español](#español)

---

<a name="english"></a>
## 🇬🇧 English

A universal command-line tool to monitor blockchain node synchronization status. Currently supports **Hive Engine** and **Blurt** nodes.

### Features

- ✅ **Real-time monitoring** of node synchronization
- ✅ **Automatic velocity detection** - knows if your node is catching up or falling behind
- ✅ **ETA calculation** - estimates time to full synchronization
- ✅ **Multi-chain support** - Hive Engine and Blurt (easily extensible)
- ✅ **Bilingual** - English and Spanish interface
- ✅ **Configurable** - Custom RPC endpoints and update intervals
- ✅ **Cross-platform** - Works on Windows, Linux, and macOS

### Installation

```bash
# Clone the repository
git clone https://github.com/yourusername/node-sync-monitor.git
cd node-sync-monitor

# Install dependencies
pip install requests

# Run
python node_monitor.py
```

### Quick Start

```bash
# Single check (Hive Engine)
python node_monitor.py

# Continuous monitoring (updates every 60 seconds)
python node_monitor.py --continuous

# Monitor Blurt node
python node_monitor.py --chain blurt --continuous

# Spanish interface
python node_monitor.py --lang es --continuous

# Custom update interval (every 30 seconds)
python node_monitor.py --continuous --interval 30
```

### Usage

```
python node_monitor.py [OPTIONS]

Options:
  --chain {hive-engine,blurt}  Blockchain to monitor (default: hive-engine)
  --local URL                  Local node RPC URL
  --public URL                 Public node RPC URL
  --continuous, -c             Run continuous monitoring
  --interval SECONDS, -i       Update interval in seconds (default: 60)
  --lang {en,es}, -l           Language (default: en)
  -h, --help                   Show help message
```

### Configuration

The tool uses a `node_monitor_config.json` file. You can point the `nodes` field to a local JSON file OR a remote URL (e.g., a GitHub Gist) to keep your node list updated automatically.

Default configuration:

```json
{
  "hive-engine": {
    "local_rpc": "http://localhost:5000",
    "public_rpc": "https://api.hive-engine.com/rpc",
    "nodes": "nodes_hive_engine.json",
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
```

### External Node Lists

You can modify `nodes_hive_engine.json` to add or remove public nodes without touching the code:

```json
[
  "https://herpc.kanibot.com",
  "https://api.hive-engine.com/rpc",
  "https://api.hive.blog"
]
```

### Example Output

```
======================================================================
  HIVE-ENGINE NODE SYNC MONITOR
======================================================================

Timestamp: 2025-12-21 17:30:45
Chain: hive-engine

Local Node:  55,223,450 blocks
Public Node: 55,229,520 blocks

----------------------------------------------------------------------
Difference:  6,070 blocks
Progress:    99.9890% synchronized
Status:      [>>] SYNCING

----------------------------------------------------------------------
Velocity:    +45.2 blocks/min (CATCHING UP)
ETA to sync: 2.2h

======================================================================

Measurements: 5
Monitoring since: 17:25:30
```

### Adding Support for Other Blockchains

To add support for another blockchain, edit `node_monitor_config.json`:

```json
{
  "your-chain": {
    "local_rpc": "http://localhost:PORT",
    "public_rpc": "https://public-node-url",
    "method": "rpc_method_name",
    "block_key": "path.to.block.number"
  }
}
```

Then run:
```bash
python node_monitor.py --chain your-chain --continuous
```

### Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

### License

MIT License - see LICENSE file for details

### Support

If you find this tool useful, consider supporting the project:
- Hive: @yourusername
- Blurt: @yourusername

---

<a name="español"></a>
## 🇪🇸 Español

Una herramienta universal de línea de comandos para monitorear el estado de sincronización de nodos blockchain. Actualmente soporta nodos de **Hive Engine** y **Blurt**.

### Características

- ✅ **Monitoreo en tiempo real** del estado de sincronización
- ✅ **Detección automática de velocidad** - sabe si tu nodo está adelantando o retrasándose
- ✅ **Cálculo de ETA** - estima el tiempo hasta la sincronización completa
- ✅ **Soporte multi-cadena** - Hive Engine y Blurt (fácilmente extensible)
- ✅ **Bilingüe** - Interfaz en inglés y español
- ✅ **Configurable** - Endpoints RPC personalizados e intervalos de actualización
- ✅ **Multi-plataforma** - Funciona en Windows, Linux y macOS

### Instalación

```bash
# Clonar el repositorio
git clone https://github.com/yourusername/node-sync-monitor.git
cd node-sync-monitor

# Instalar dependencias
pip install requests

# Ejecutar
python node_monitor.py
```

### Inicio Rápido

```bash
# Verificación única (Hive Engine)
python node_monitor.py

# Monitoreo continuo (actualiza cada 60 segundos)
python node_monitor.py --continuous

# Monitorear nodo Blurt
python node_monitor.py --chain blurt --continuous

# Interfaz en español
python node_monitor.py --lang es --continuous

# Intervalo personalizado (cada 30 segundos)
python node_monitor.py --continuous --interval 30
```

### Uso

```
python node_monitor.py [OPCIONES]

Opciones:
  --chain {hive-engine,blurt}  Blockchain a monitorear (default: hive-engine)
  --local URL                  URL RPC del nodo local
  --public URL                 URL RPC del nodo público
  --continuous, -c             Ejecutar monitoreo continuo
  --interval SEGUNDOS, -i      Intervalo de actualización en segundos (default: 60)
  --lang {en,es}, -l           Idioma (default: en)
  -h, --help                   Mostrar mensaje de ayuda
```

### Configuración

La herramienta utiliza un archivo `node_monitor_config.json`. Puedes apuntar el campo `nodes` a un archivo JSON local O una URL remota (ej. un GitHub Gist) para mantener tu lista de nodos actualizada automáticamente.

Configuración por defecto:

```json
{
  "hive-engine": {
    "local_rpc": "http://localhost:5000",
    "public_rpc": "https://api.hive-engine.com/rpc",
    "nodes": "nodes_hive_engine.json",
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
```

### Listas de Nodos Externas

Puedes modificar `nodes_hive_engine.json` para añadir o quitar nodos públicos sin tocar el código:

```json
[
  "https://herpc.kanibot.com",
  "https://api.hive-engine.com/rpc",
  "https://api.hive.blog"
]
```

### Ejemplo de Salida

```
======================================================================
  HIVE-ENGINE MONITOR DE SINCRONIZACION DE NODO
======================================================================

Fecha/Hora: 2025-12-21 17:30:45
Cadena: hive-engine

Nodo Local:  55,223,450 bloques
Nodo Publico: 55,229,520 bloques

----------------------------------------------------------------------
Diferencia:  6,070 bloques
Progreso:    99.9890% sincronizado
Estado:      [>>] SINCRONIZANDO

----------------------------------------------------------------------
Velocidad:    +45.2 bloques/min (ADELANTANDO)
Tiempo estimado: 2.2h

======================================================================

Mediciones: 5
Monitoreando desde: 17:25:30
```

### Agregar Soporte para Otras Blockchains

Para agregar soporte para otra blockchain, edita `node_monitor_config.json`:

```json
{
  "tu-cadena": {
    "local_rpc": "http://localhost:PUERTO",
    "public_rpc": "https://url-nodo-publico",
    "method": "nombre_metodo_rpc",
    "block_key": "ruta.al.numero.de.bloque"
  }
}
```

Luego ejecuta:
```bash
python node_monitor.py --chain tu-cadena --continuous
```

### Contribuciones

¡Las contribuciones son bienvenidas! Por favor, siéntete libre de enviar un Pull Request.

### Licencia

Licencia MIT - ver archivo LICENSE para detalles

### Soporte

Si encuentras útil esta herramienta, considera apoyar el proyecto:
- Hive: @yourusername
- Blurt: @yourusername

---

## 📝 Changelog

### v1.0.0 (2025-12-21)
- Initial release
- Support for Hive Engine and Blurt
- Bilingual interface (English/Spanish)
- Automatic velocity detection
- ETA calculation
- Configurable RPC endpoints
