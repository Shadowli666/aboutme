import os
import re

def verify_report(file_path):
    print(f"Verifying report: {file_path}")
    
    # 1. Check if the file exists
    if not os.path.exists(file_path):
        print("FAIL: File does not exist")
        return False
    print("PASS: File exists")

    # 2. Check if the file has content and is readable (basic markdown validation)
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
    except Exception as e:
        print(f"FAIL: File cannot be read: {e}")
        return False
    
    if not content.strip():
        print("FAIL: File is empty")
        return False
    print("PASS: File is readable and non-empty")
    
    # Basic Markdown check: check that there is at least one markdown header (#)
    if not content.startswith('#'):
        print("WARNING: File does not start with a h1 header (#)")
    else:
        print("PASS: Valid basic markdown structure")

    # 3. Find HTTP/HTTPS links
    # Clickable markdown links format: [text](url)
    link_pattern = re.compile(r'\[.*?\]\((https?://.*?)\)')
    links = link_pattern.findall(content)
    
    print(f"Found {len(links)} links:")
    for link in links:
        print(f" - {link}")
        
    if len(links) >= 5:
        print("PASS: Contains at least 5 clickable HTTP/HTTPS links")
    else:
        print(f"FAIL: Only found {len(links)} links, need at least 5")
        return False
        
    # Additional checks: Check presence of core sections and candidates/companies
    required_keywords = [
        "Luis Felipe Moreno Oropeza",
        "Automattic",
        "Doist",
        "Clevertech",
        "Lemon.io",
        "GitLab",
        "Match Score",
        "application strategy"
    ]
    
    for kw in required_keywords:
        if kw.lower() not in content.lower():
            print(f"FAIL: Missing required keyword '{kw}'")
            return False
            
    print("PASS: All required keywords are present")
    print("Verification completed successfully!")
    return True

if __name__ == "__main__":
    report_path = "/home/akira/Proyectos/aboutme/ofertas/teamwork-preview.md"
    success = verify_report(report_path)
    if not success:
        exit(1)
