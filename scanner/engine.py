import os
from .rules import RULES

def scan_directory(scan_obj, directory_path):
    from vulnerabilities.models import Vulnerability
    
    for root,_,files in os.walk(directory_path):
        for file in files:
            file_path = os.path.join(root,file)
            
            try:
                with open(file_path, 'r', errors="ignore") as f:
                    for i, line in enumerate(f,start=1):
                        for rule in RULES:
                            if rule['pattern'].search(line):
                                Vulnerability.objects.create(
                                    scan = scan_obj,
                                    file_path = file_path,
                                    line_number = i,
                                    Vulnerability_type = rule['name'],
                                    severity = rule['severity'],
                                    code_snippet = line.strip(),
                                ) 
            except Exception as e:
                print(f'Failed to scan {file_path} : {e}')
                        