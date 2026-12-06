import { defineConfig } from 'vitepress'

export default defineConfig({
  lang: 'zh-CN',
  title: 'XPY Keystone 用户手册',
  description: 'XPY Keystone 安装、配置、证书管理与故障排查指南',
  base: '/xpy-keystone/',
  cleanUrls: true,
  lastUpdated: true,
  themeConfig: {
    siteTitle: 'XPY Keystone 手册',
    nav: [
      { text: '开始使用', link: '/' },
      { text: '使用指南', link: '/guide/installation' },
      { text: '故障排查', link: '/troubleshooting/' },
      { text: '常见问题', link: '/faq/' },
      { text: '诊断与反馈', link: '/diagnostics' },
      { text: '关于项目', link: '/about' },
      { text: 'GitHub', link: 'https://github.com/YDYBXPY-x/xpy-keystone' }
    ],
    sidebar: [
      {
        text: '开始使用',
        items: [
          { text: '手册首页与快速导航', link: '/' },
          { text: '关于项目与反馈', link: '/about' },
          { text: '诊断材料准备', link: '/diagnostics' },
          { text: '安装与更新', link: '/guide/installation' },
          { text: '首次启动与连接状态', link: '/guide/first-run' }
        ]
      },
      {
        text: '日常管理',
        items: [
          { text: '证书与 Keybox', link: '/guide/keybox' },
          { text: '应用作用域与身份绑定', link: '/guide/app-scope' },
          { text: '备份与恢复', link: '/guide/backup' }
        ]
      },
      {
        text: '问题处理',
        items: [
          { text: '故障排查总流程', link: '/troubleshooting/' },
          { text: '完整性、KeyMint 与 SOTER', link: '/troubleshooting/integrity-and-soter' },
          { text: '常见问题', link: '/faq/' }
        ]
      }
    ],
    search: {
      provider: 'local',
      options: {
        locales: {
          root: {
            translations: {
              button: { buttonText: '搜索文档', buttonAriaLabel: '搜索文档' },
              modal: {
                noResultsText: '没有找到结果',
                resetButtonTitle: '清除搜索条件',
                footer: { selectText: '选择', navigateText: '切换', closeText: '关闭' }
              }
            }
          }
        }
      }
    },
    editLink: {
      pattern: 'https://github.com/YDYBXPY-x/xpy-keystone/edit/master/docs/:path',
      text: '在 GitHub 上编辑此页'
    },
    socialLinks: [{ icon: 'github', link: 'https://github.com/YDYBXPY-x/xpy-keystone' }],
    footer: {
      message: 'GitHub 是项目主站 · Gitee 是国内下载镜像 · 模块内更新继续使用 Gitee',
      copyright: '文档内容以当前发布版本和设备界面为准。'
    }
  }
})
