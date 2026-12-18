"""Project-specific analytics and ownership verification."""
GA4 = 'G-D07NWMQE7W'
CLARITY = 'zdr3xzsnwm'
GSC = 'k0H-nyTUflmdVI6Khqc_AIBENBQOSVm6VgiliShkSqk'

def apply(pages):
    code = """<!-- Google Analytics 4 -->
<script async src="https://www.googletagmanager.com/gtag/js?id=G-D07NWMQE7W"></script>
<script>
window.dataLayer = window.dataLayer || [];
function gtag(){dataLayer.push(arguments);}
gtag('js', new Date());
gtag('config', 'G-D07NWMQE7W');
</script>
<!-- Microsoft Clarity -->
<script>
(function(c,l,a,r,i,t,y){
 c[a]=c[a]||function(){(c[a].q=c[a].q||[]).push(arguments)};
 t=l.createElement(r);t.async=1;t.src="https://www.clarity.ms/tag/"+i;
 y=l.getElementsByTagName(r)[0];y.parentNode.insertBefore(t,y);
})(window, document, "clarity", "script", "zdr3xzsnwm");
</script>"""
    for path in pages:
        verification = '<meta name="google-site-verification" content="' + GSC + '">' if path == '/' else ''
        pages[path] = pages[path].replace('</head>', verification + code + '</head>')
    pages['/privacy/'] = pages['/privacy/'].replace('This version has no account system, forms, advertising pixels or configured analytics. It does not ask you to submit personal information.', 'This site uses Google Analytics 4 to understand website traffic and Microsoft Clarity to understand interactions through heatmaps and session recordings. These services may process technical identifiers, device information and usage data, and may use cookies. This site has no account system and does not ask you to submit personal information.').replace('<p>A production privacy notice', '<p>Learn more about <a href="https://policies.google.com/privacy">Google’s privacy practices</a> and <a href="https://privacy.microsoft.com/privacystatement">Microsoft’s privacy practices</a>.</p><p>A production privacy notice')
