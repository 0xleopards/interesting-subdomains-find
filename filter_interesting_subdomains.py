#!/usr/bin/env python3
"""
filter_interesting_subdomains.py

This script filters only "interesting" subdomains from an existing list of subdomains.

Usage:
    python3 filter_interesting_subdomains.py -i subdomains.txt -o interesting.txt

Where:
    -i => input subdomain list file (one subdomain per line)
    -o => output file (optional, if provided it will write interesting subdomains to that file)

"""

import argparse

BANNER = r"""
                ____       __                                __    
               / __ \_  __/ /__  ____  ____  ____ __________/ /____
              / / / / |/_/ / _ \/ __ \/ __ \/ __ `/ ___/ __  / ___/
             / /_/ />  </ /  __/ /_/ / /_/ / /_/ / /  / /_/ (__  ) 
             \____/_/|_/_/\___/\____/ .___/\__,_/_/   \__,_/____/  
                                   /_/  
                  0xleopards - Interesting Subdomain Filter
"""

INTERESTING_KEYWORDS = [
    'admin', 'panel', 'login', 'cpanel', 'webmail', 'mail', 'dev', 'test', 'staging',
    'api', 'internal', 'backup', 'old', 'beta', 'stage', 'portal'
]

def is_interesting(name: str) -> bool:
    name_lower = name.lower()
    for kw in INTERESTING_KEYWORDS:
        if kw in name_lower:
            return True
    return False

def main():
    parser = argparse.ArgumentParser(description='0xleopards Interesting Subdomain Filter')
    parser.add_argument('-i', '--input', required=True, help='Path to input file with subdomains')
    parser.add_argument('-o', '--output', help='Path to output file for interesting subdomains')
    args = parser.parse_args()

    print(BANNER)

    try:
        with open(args.input, 'r', encoding='utf-8') as f:
            subdomains = [line.strip() for line in f if line.strip()]
    except Exception as e:
        print(f"[!] Could not read input file: {e}")
        return

    interesting = [s for s in subdomains if is_interesting(s)]

    print(f"[*] Loaded {len(subdomains)} subdomains from {args.input}")
    print(f"[*] Found {len(interesting)} interesting subdomains:\n")

    for s in interesting:
        print(s)

    if args.output:
        try:
            with open(args.output, 'w', encoding='utf-8') as f:
                for s in interesting:
                    f.write(s + "\n")
            print(f"\n[+] Interesting subdomains written to {args.output}")
        except Exception as e:
            print(f"[!] Could not write output file: {e}")

if __name__ == "__main__":
    main()
