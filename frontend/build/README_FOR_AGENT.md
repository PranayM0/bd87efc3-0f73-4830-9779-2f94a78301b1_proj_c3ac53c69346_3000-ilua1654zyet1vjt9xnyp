# AGENT INSTRUCTIONS - Meme Coin Landing Page Generator

## Purpose
This sandbox is designed for creating meme coin landing pages using HTML, CSS, and vanilla JavaScript.

## Directory Structure
- /home/user/project/ - Main working directory
- Create your landing page files here (index.html, style.css, script.js)
- All static assets (images, fonts) should be placed in appropriate subdirectories

## Error Logging
All client-side JavaScript errors are automatically logged to:
- /var/log/supervisor/client_errors.log

Simply read this file to see all browser errors. No API calls needed.

## Best Practices
- Keep it simple: Use plain HTML, CSS, and vanilla JavaScript
- Make it responsive: Ensure mobile-friendly design
- Add animations: Use CSS animations for engaging effects
- Optimize: Minimize dependencies and keep load times fast

## Typical Landing Page Structure
/home/user/project/
  - index.html          # Main landing page
  - style.css           # All styles
  - script.js           # Interactive elements
  - background.webp     # Background image
  - font/               # Custom fonts

## Reading Errors (Agent)
```python
# Read all client-side errors
errors_log = sandbox.files.read("/var/log/supervisor/client_errors.log")

# Parse JSON lines
import json
errors = []
for line in errors_log.strip().splitlines():
    if line:
        errors.append(json.loads(line))

# Clear errors before next iteration
sandbox.files.write("/var/log/supervisor/client_errors.log", "")
```
