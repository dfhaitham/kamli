$html = (Invoke-WebRequest -Uri 'https://www.youtube.com/results?search_query=%D8%B3%D8%B9%D9%8A%D8%AF+%D8%A7%D9%84%D9%83%D9%85%D9%84%D9%8A+%D8%A7%D9%84%D8%AD%D8%AF%D9%8A%D8%AB').Content
[regex]::Matches($html, 'watch\?v=([a-zA-Z0-9_-]{11})') | ForEach-Object { $_.Groups[1].Value } | Select-Object -Unique | Select-Object -First 4
