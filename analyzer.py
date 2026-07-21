#!/usr/bin/env python3
"""Log Statistics Analyzer - Log Dosyası Analiz Aracı"""
import sys, re, os
from collections import Counter, defaultdict
from datetime import datetime

class LogAnalyzer:
    def __init__(self, filepath):
        self.filepath = filepath
        self.lines = []
        self.load()

    def load(self):
        for enc in ['utf-8', 'latin-1', 'cp1252']:
            try:
                with open(self.filepath, 'r', encoding=enc) as f:
                    self.lines = f.readlines()
                return
            except: continue

    def stats(self):
        print(f"\n  \033[1mLOG İSTATİSTİKLERİ\033[0m")
        print(f"  {'-'*40}")
        print(f"  Dosya: {os.path.basename(self.filepath)}")
        print(f"  Toplam Satır: {len(self.lines)}")
        print(f"  Boyut: {os.path.getsize(self.filepath)/1024:.1f} KB")

        # Seviye analizi
        levels = Counter()
        for line in self.lines:
            if 'ERROR' in line.upper(): levels['ERROR'] += 1
            elif 'WARN' in line.upper(): levels['WARNING'] += 1
            elif 'INFO' in line.upper(): levels['INFO'] += 1
            elif 'DEBUG' in line.upper(): levels['DEBUG'] += 1

        if levels:
            print(f"\n  Seviye Dağılımı:")
            for level, count in levels.most_common():
                color = '\033[91m' if level == 'ERROR' else ('\033[93m' if level == 'WARNING' else '\033[92m')
                print(f"    {color}{level}: {count}\033[0m")

        # IP analizi
        ip_pattern = r'\b(?:\d{1,3}\.){3}\d{1,3}\b'
        ips = []
        for line in self.lines:
            ips.extend(re.findall(ip_pattern, line))
        if ips:
            print(f"\n  En Sık IP Adresleri:")
            for ip, count in Counter(ips).most_common(10):
                print(f"    {ip}: {count}")

    def search(self, query):
        results = [l for l in self.lines if query.lower() in l.lower()]
        print(f"\n  Arama: '{query}' ({len(results)} sonuç)")
        for line in results[:20]:
            print(f"  {line.rstrip()[:100]}")

    def errors(self):
        errors = [l for l in self.lines if 'ERROR' in l.upper()]
        print(f"\n  Hatalar ({len(errors)} adet):")
        for line in errors[:20]:
            print(f"  \033[91m{line.rstrip()[:100]}\033[0m")

def main():
    if len(sys.argv) < 2:
        print("  Kullanım: python analyzer.py <log_dosyası> [stats|search|errors]")
        return

    analyzer = LogAnalyzer(sys.argv[1])
    cmd = sys.argv[2] if len(sys.argv) > 2 else 'stats'

    if cmd == 'stats': analyzer.stats()
    elif cmd == 'search' and len(sys.argv) > 3: analyzer.search(sys.argv[3])
    elif cmd == 'errors': analyzer.errors()
    else: analyzer.stats()

if __name__ == '__main__': main()
