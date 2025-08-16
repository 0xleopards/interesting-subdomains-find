# Subdomain Enum 0xleopards

A lightweight Python script to filter **interesting subdomains** from an existing list of subdomains. Designed for security researchers and penetration testers.

## ✨ Features
- Filters only subdomains containing common keywords like `admin`, `dev`, `test`, `api`, `backup`, etc.
- Works with any text file of subdomains (one per line).
- Optionally saves interesting subdomains to a separate output file.
- Simple CLI interface.

## 🚀 Usage
```bash
python3 filter_interesting_subdomains.py -i subdomains.txt -o interesting.txt
```

### Arguments
- `-i`, `--input` : Path to input file with subdomains (required)
- `-o`, `--output`: Path to output file for interesting subdomains (optional)

### Example
```bash
python3 filter_interesting_subdomains.py -i all_subdomains.txt -o interesting.txt
```

This will:
- Load all subdomains from `all_subdomains.txt`
- Filter only interesting ones (e.g., `admin.example.com`, `api.example.com`)
- Save them into `interesting.txt`

## ⚠️ Disclaimer
This project is for **educational and authorized security testing purposes only**. Do not use it against targets without explicit permission. Unauthorized use may violate laws.

