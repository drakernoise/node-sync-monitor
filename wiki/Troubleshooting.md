# Troubleshooting

## Common Issues

### "Local node is OFFLINE"

**Cause:** The monitor cannot connect to your local node URL.
**Solution:**
1. Check if your node is running (Docker, systemd, etc.).
2. Verify the port in `node_monitor_config.json` matches your node's port.
3. Check firewall settings.

### "Public node is OFFLINE"

**Cause:** The monitor failed to connect to ANY of the public nodes listed.
**Solution:**
1. Check your internet connection.
2. Update your `nodes_hive_engine.json` (or equivalent) with working nodes.
3. Check if the blockchain network itself is down.

### "UnicodeEncodeError" on Windows

**Cause:** Your console doesn't support special characters like ✓ or ✗.
**Solution:**
The latest version (v1.1.0+) uses ASCII characters (`[OK]`, `[ERROR]`) to prevent this. Ensure you are using the latest version.

### Slow Updates / Freezing

**Cause:** Network timeout when checking dead nodes.
**Solution:**
The tool automatically fails over, but if many nodes are down, it might take a few seconds to find a good one. The timeout per node is set to 5 seconds.
