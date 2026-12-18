# UX审计（修改前）
栈：Python静态生成器build.py + vi2.py后处理，dist目录式路由；CSS共享，无运行时框架。部署为localhost:8765本地预览。无数据库和生产配置。
可复用：品牌色、Logo、已授权WebP、来源链接、原生details、静态导航与无索引设置。
P0：导航缺Start Here，手机6项换行；正文16px偏小；文章无直接答案及目录；模板CSS叠加导致维护困难。
P1：无确定性内容发现工具、无产品对比模板；真实产品字段不全，不可直接推荐。
SEO：现有canonical与noindex均保留；无sitemap，新增预览URL清单，不改变禁止索引；无评论schema，保持不造评分。
性能：WebP已优化；Google字体通过CSS import延后请求；迁移为head字体link并保留swap；无重型JS。
转化：无已验证联盟链接，因此不能为了转化补造Check Price按钮。可提供公开数据对比及阅读入口。
文件：build.py、vi2.py、新增ux.py及轻量finder.js、docs。
