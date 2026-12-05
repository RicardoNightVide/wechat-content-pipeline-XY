# 微信公众号内容生产流水线 Skill

通用公众号内容生产 Skill，适用于多行业、多账号，不内置特定行业或年龄人群分类。

## 能力
- 选题评估与内容角度设计
- 资料检索与来源核验
- 文章结构规划和原创写作
- 标题、摘要、配图规划
- Markdown 转公众号内联 HTML
- HTML 基础检查
- CSV 运营数据基础复盘
- 发布前合规与人工确认闸门

## 安装
将整个 Skill 文件夹放入 WorkBuddy、豆包或其他支持 Skill 的本地 Skill 目录，并按对应平台的加载规则启用。

## 使用方式
- “使用公众号流水线，围绕这个主题做一篇资料扎实的原创文章：……”
- “先评估这篇文章是否值得参考，不要直接改写：URL”
- “把这份资料整理成公众号文章，附来源清单和排版HTML。”
- “根据这份CSV做公众号运营复盘。”

## 脚本环境
建议 Python 3.10+。排版、HTML检查和数据复盘脚本使用标准库。脚本仅生成本地文件，不会自动登录或发布公众号。

## 重要限制
联网检索能力取决于宿主AI工具及网络权限；公众号草稿箱/发布需要单独配置官方接口、凭据和IP白名单。本包不包含账号凭据，不承诺“解压即全自动发布”。

## 目录
```text
wechat-content-pipeline/
├── SKILL.md
├── README.md
├── LICENSE-NOTICE.md
├── references/
│   ├── editorial-workflow.md
│   ├── fact-checking.md
│   └── compliance-checklist.md
└── scripts/
    ├── md2wechat_html.py
    ├── verify_html.py
    ├── analytics_report.py
    └── sample_metrics.csv
```
