# Architecture & Development

## Project Structure

```
node-sync-monitor/
├── node_monitor.py          # Main application logic
├── node_monitor_config.json # User configuration (generated)
├── nodes_*.json             # External node lists
├── wiki/                    # Documentation
└── .github/                 # Community templates & workflows
```

## How It Works

1. **Initialization:** Loads config and translations.
2. **Node Selection:** Checks the active public node. If it fails, iterates through the list (`get_best_public_node`) to find a working one.
3. **Sync Check:**
   - Fetches local block height.
   - Fetches public block height.
   - Calculates difference and progress %.
4. **Velocity Calculation:**
   - Stores block headers in a history buffer.
   - Compares the rate of local block processing vs. real time.
   - Determines: `CATCHING UP`, `FALLING BEHIND`, or `STALLED`.
5. **Display:** Renders the dashboard and countdown timer.

## Extending

To add a new blockchain:
1. Add a new entry to `node_monitor_config.json`.
2. Define the `local_rpc`, `public_rpc`, and `nodes` file.
3. Define the RPC `method` and `block_key` path.

No Python code changes are required!
