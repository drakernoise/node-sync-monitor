# Contributing to Blockchain Node Sync Monitor

Thank you for your interest in contributing! This project welcomes contributions from the community.

## How to Contribute

### Reporting Bugs

If you find a bug, please open an issue with:
- A clear description of the problem
- Steps to reproduce
- Expected vs actual behavior
- Your environment (OS, Python version, blockchain)

### Suggesting Features

Feature requests are welcome! Please open an issue describing:
- The feature you'd like to see
- Why it would be useful
- How it might work

### Adding Support for New Blockchains

To add support for a new blockchain:

1. **Update `config.example.json`:**
```json
{
  "your-blockchain": {
    "local_rpc": "http://localhost:PORT",
    "public_rpc": "https://public-node-url",
    "method": "rpc_method_name",
    "block_key": "path.to.block.number"
  }
}
```

2. **Test it:**
```bash
python node_monitor.py --chain your-blockchain --continuous
```

3. **Update README.md** with the new blockchain

4. **Submit a Pull Request**

### Code Style

- Follow PEP 8 for Python code
- Use meaningful variable names
- Add comments for complex logic
- Keep functions focused and small

### Pull Request Process

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Make your changes
4. Test thoroughly
5. Commit with clear messages (`git commit -m 'Add amazing feature'`)
6. Push to your fork (`git push origin feature/amazing-feature`)
7. Open a Pull Request

### Translation Contributions

We welcome translations! To add a new language:

1. Add your language to the `TRANSLATIONS` dict in `node_monitor.py`
2. Translate all strings
3. Update the `--lang` argument choices
4. Test the translation
5. Submit a PR

### Testing

Before submitting a PR, please test:
- Single check mode
- Continuous monitoring mode
- Both languages (if applicable)
- Different blockchains (if applicable)

## Community

- Be respectful and constructive
- Help others in issues and discussions
- Share your use cases and feedback

## License

By contributing, you agree that your contributions will be licensed under the MIT License.

Thank you for making this project better! 🚀
