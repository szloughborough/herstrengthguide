# QA结果
通过（真实执行）：Python生产构建17页；全部页面HTTP200、内部路径/资源存在、每页1H1/1canonical、noindex保留。
真实浏览器：三问表单选择并提交，返回训练/蛋白/植物比较相关阅读；手机菜单展开、Escape关闭操作；plant筛选仅保留1条植物来源；390px文档375px无横向溢出。
颜色token按WCAG相对亮度公式计算，见design-system.md；未将粉色配白字作正文按钮。
未运行：Lighthouse、axe、真实屏幕阅读器、200%全站缩放、现场75分位Core Web Vitals。不能保证LCP/INP/CLS目标或完整WCAG2.2AA。
失败/限制：精确推荐排名与已验证购买CTA仍无证据，故不显示；公开联系邮箱未提供，Contact只说明更正材料和预览状态，无收集表单；无真实临床reviewer。
未生产部署。
