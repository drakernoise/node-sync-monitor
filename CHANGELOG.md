# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.1.0] - 2025-12-21

### Added
- Dynamic loading of node lists from external JSON files or URLs
- `nodes_hive_engine.json` and `nodes_blurt.json` default lists
- Better failover logic for public nodes
- Real-time countdown timer in console
- Improved dashboard UI (clears screen cleanly)

### Changed
- Refactored `node_monitor.py` to remove hardcoded node lists
- Updated configuration structure to support file paths in `nodes` field

## [1.0.0] - 2025-12-21

### Added
- Initial release
- Support for Hive Engine blockchain monitoring
- Support for Blurt blockchain monitoring
- Bilingual interface (English and Spanish)
- Single check mode
- Continuous monitoring mode with configurable intervals
- Automatic velocity detection (catching up vs falling behind)
- ETA calculation for full synchronization
- Configurable RPC endpoints via JSON config file
- Session summary on exit
- Cross-platform support (Windows, Linux, macOS)
- Quick start scripts for Windows and Unix systems
- Comprehensive documentation (README, EXAMPLES, CONTRIBUTING)
- MIT License

### Features
- Real-time sync status monitoring
- Progress percentage calculation
- Smart status indicators (SYNCED, ALMOST_SYNCED, SYNCING, FAR_BEHIND)
- Block difference tracking
- Velocity measurement (blocks per minute)
- Time-to-sync estimation
- Multi-measurement history
- Clean, formatted console output
- Error handling for offline nodes
- Configurable update intervals

## [Unreleased]

### Planned for v1.1.0
- Web dashboard interface
- Email/Discord/Telegram notifications
- Export to CSV/JSON
- Historical data visualization
- Support for more blockchains (Steem, Hive mainnet)
- Docker support
- Prometheus metrics export

### Planned for v2.0.0
- Multi-node monitoring (monitor multiple nodes simultaneously)
- Graphical charts and trends
- Alert thresholds configuration
- REST API endpoint
- Database storage for historical data
- Performance metrics (CPU, RAM, disk usage)

## Version History

- **v1.0.0** (2025-12-21) - Initial public release

---

## How to Contribute

See [CONTRIBUTING.md](CONTRIBUTING.md) for details on how to contribute to this project.

## Support

If you encounter any issues or have questions:
- Open an issue on GitHub
- Check the [EXAMPLES.md](EXAMPLES.md) for usage examples
- Read the [README.md](README.md) for detailed documentation
