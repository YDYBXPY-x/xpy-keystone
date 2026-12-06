import { defineConfig } from 'vitepress'

export default defineConfig({
  lang: 'zh-CN',
  title: 'XPY Keystone 帮助中心',
  description: 'XPY Keystone 用户文档、安装说明与常见问题',
  base: '/xpy-keystone/',
  cleanUrls: true,
  lastUpdated: true,
  themeConfig: {
    siteTitle: 'XPY Keystone',
    nav: [
      { text: '使用指南', link: '/guide/installation' },
      { text: '常见问题', link: '/faq/' },
      { text: 'Gitee', link: 'https://gitee.com/ydybxpy/xpy-keystone' },
      { text: 'GitHub', link: 'https://github.com/YDYBXPY-x/xpy-keystone' }
    ],
    sidebar: [
      { text: '开始使用', items: [
        { text: '帮助中心', link: '/' },
        { text: '安装与更新', link: '/guide/installation' },
        { text: '首次打开与连接状态', link: '/guide/first-run' }
      ] },
      { text: '功能指南', items: [
        { text: '证书与 Keybox', link: '/guide/keybox' },
        { text: '应用作用域', link: '/guide/app-scope' },
        { text: '备份与恢复', link: '/guide/backup' }
      ] },
      { text: '问题排查', items: [
        { text: '常见问题', link: '/faq/' },
        { text: '故障排查索引', link: '/troubleshooting/' },
        { text: '认证、KeyMint 与 SOTER', link: '/troubleshooting/integrity-and-soter' }
      ] }
    ],
    search: {
      provider: 'local',
      options: { locales: { root: { translations: {
        button: { buttonText: '搜索文档', buttonAriaLabel: '搜索文档' },
        modal: { noResultsText: '没有找到结果', resetButtonTitle: '清除搜索条件', footer: {
          selectText: '选择', navigateText: '切换', closeText: '关闭'
        } }
      } } } }
    },
    editLink: {
      pattern: 'https://github.com/YDYBXPY-x/xpy-keystone/edit/master/docs/:path',
      text: '在 GitHub 上编辑此页'
    },
    socialLinks: [{ icon: 'github', link: 'https://github.com/YDYBXPY-x/xpy-keystone' }],
    footer: { message: 'XPY Keystone 用户帮助文档', copyright: '文档内容以当前发布版本为准。' }
  }
})
