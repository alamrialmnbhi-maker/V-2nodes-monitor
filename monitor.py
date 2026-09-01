<!DOCTYPE html>
<html dir="rtl" lang="ar">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>V2Nodes Monitor</title>
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; font-family: system-ui, sans-serif; }
        body { background: #0a0e27; color: #fff; padding: 20px; min-height: 100vh; display: flex; justify-content: center; }
        .container { max-width: 600px; width: 100%; }
        h1 { text-align: center; font-size: 24px; background: linear-gradient(45deg, #00f5a0, #00d9f5); -webkit-background-clip: text; -webkit-text-fill-color: transparent; margin-bottom: 20px; }
        .info { text-align: center; color: #8892b0; font-size: 13px; margin: 10px 0; }
        .server-card { background: rgba(255,255,255,0.05); padding: 15px; border-radius: 12px; margin-bottom: 10px; border: 1px solid rgba(255,255,255,0.06); }
        .server-card .link { font-size: 11px; color: #00ff88; word-break: break-all; background: #0d112b; padding: 8px; border-radius: 6px; margin-top: 5px; }
        .status { display: inline-block; padding: 2px 10px; border-radius: 20px; font-size: 12px; background: #00ff8833; color: #00ff88; }
        .btn { background: #00ff88; border: none; padding: 10px 20px; border-radius: 25px; font-weight: 700; color: #0a0e27; cursor: pointer; }
        .footer { text-align: center; color: #495670; font-size: 11px; margin-top: 20px; }
    </style>
</head>
<body>
    <div class="container">
        <h1>🔍 V2Nodes Monitor</h1>
        <p class="info">🟢 يعرض فقط الخوادم الشغالة (تم تعديل المنفذ والهوست)</p>
        <button class="btn" onclick="refresh()">🔄 تحديث</button>
        <div id="servers"></div>
        <p class="footer">⚡ يتم التحديث تلقائياً | تم حذف التالف</p>
    </div>
    <script>
        async function loadServers() {
            const res = await fetch('/api/servers');
            const data = await res.json();
            const container = document.getElementById('servers');
            container.innerHTML = '';
            if (data.status === 'success' && data.servers.length > 0) {
                container.innerHTML = `<p class="info">📊 عدد الخوادم الشغالة: ${data.count}</p>`;
                data.servers.forEach(link => {
                    const card = document.createElement('div');
                    card.className = 'server-card';
                    card.innerHTML = `
                        <span class="status">✅ شغال (معدل)</span>
                        <div class="link">${link}</div>
                        <button class="btn" style="margin-top:8px;padding:5px 15px;font-size:12px;" onclick="copyLink('${link}')">📋 نسخ</button>
                    `;
                    container.appendChild(card);
                });
            } else {
                container.innerHTML = '<p style="text-align:center;color:#f5a623;">⚠️ لا توجد خوادم شغالة حالياً</p>';
            }
        }
        function copyLink(link) {
            navigator.clipboard.writeText(link).then(() => alert('📋 تم النسخ!'));
        }
        function refresh() { loadServers(); }
        loadServers();
        setInterval(loadServers, 300000);
    </script>
</body>
</html>
