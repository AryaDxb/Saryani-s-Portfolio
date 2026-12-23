import markdown

# read md file
with open("index.md", "r", encoding="utf-8") as file:
    md_content = file.read()

# Convert Markdown to HTML
html_content = markdown.markdown(
    md_content,
    extensions=["tables", "fenced_code"]
)

# Create HTML webpage
html = f"""
<!DOCTYPE html>
<html>
<head>
    <title>Contact</title>
    <meta charset="UTF-8">
    <style>
        body {{
            font-family: Arial;
            max-width: 900px;
            margin: 50px auto;
            line-height: 1.6;
        }}

        h1 {{
            color: #2563eb;
        }}
    </style>
</head>
<body>
    {html_content}
</body>
</html>
"""

with open("index.html", "w", encoding="utf-8") as file:
    file.write(html)
print("Website created successfully!")
