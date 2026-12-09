# Li Zhang Lab 网站

实验室网站的全部代码和内容。网站是纯静态页面，部署在 GitHub Pages 上；日常内容通过 Pages CMS 后台编辑，不需要改代码。

## 文件结构

```
index.html              网站本体（布局、样式、动效），一般不用改
data/site.json          首页：大标题、About、研究方向、数据条；各页面标题；页脚联系方式
data/team.json          团队：PI、各分组及成员、Alumni
data/products.json      Software & Tools：每个软件包及其介绍页
data/publications.json  论文
data/news.json          News & Events：活动轮播和新闻表格
media/                  后台上传的图片和 PDF
imports/                上传待批量导入的论文表格（CSV / Excel）
scripts/                批量导入脚本和表格模板
.github/workflows/      批量导入用的 GitHub Actions 工作流
.pages.yml              Pages CMS 后台的表单配置
.nojekyll               让 GitHub Pages 原样发布文件
```
## 一、部署到 GitHub Pages（只做一次）

1. **导师建仓库**：在导师的 GitHub 账号下新建一个仓库，比如 `lab-website`。
   - 免费账号的 GitHub Pages 需要仓库是 **Public**。内容本来就是公开网页，问题不大。
2. **上传文件**：把这个文件夹里的全部文件（包括以点开头的 `.pages.yml`、`.nojekyll`）上传到仓库的 `main` 分支。
3. **开启 Pages**：仓库 Settings → Pages → Source 选 “Deploy from a branch”，Branch 选 `main`，文件夹选 `/ (root)`，保存。
   - 一两分钟后网站上线，地址是 `https://<导师用户名>.github.io/lab-website/`。
   - 以后想换成自定义域名，也在这个页面设置。
4. **添加协作者**：仓库 Settings → Collaborators → Add people，输入每位同事的 GitHub 用户名。
   - 个人账号下的仓库只有所有者（导师）能邀请人，同事要在邮件里接受邀请。
   - 有人离开实验室时，在这里移除即可，他就再也不能编辑了。

## 二、开通 Pages CMS 后台（只做一次）

1. 打开 https://app.pagescms.org ，用 GitHub 账号登录。
2. 按提示安装 Pages CMS 的 GitHub App，并授权它访问 `lab-website` 这个仓库。
   - 这一步要由仓库所有者（导师）本人操作一次。
3. 完成后，后台会读取仓库里的 `.pages.yml`，左侧出现 Home page、Team Members、Software & Tools、Publications、News & Events 五个栏目。
4. 仓库 Settings → Actions → General 里确认 GitHub Actions 是开启的，并把 Workflow permissions 设为 “Read and write”，批量导入论文才能写回仓库。

之后每位同事都用自己的 GitHub 账号登录 app.pagescms.org，就能看到并编辑这个仓库。没有被加为协作者的人看不到，也改不了。后台不在实验室网站的域名下，所以不会被搜索到。

## 三、日常编辑

1. 登录 https://app.pagescms.org ，选择 `lab-website` 仓库。
2. 左侧栏目和网站从上到下对应：Home page、Team Members、Software & Tools、Publications、News & Events。
3. 在表单里修改，列表可以增加、删除、拖动排序。点 **Save** 后，网站一两分钟内自动更新。

### Home page

| 网站位置 | 后台字段 |
|---|---|
| 大标题 | Top banner：Title first part + Rotating words + Title last part。Rotating words 可加可删：两个以上会轮换打字，只有一个就固定显示，留空则不显示这一行 |
| 标题下的介绍 | Top banner → Text under the title |
| About the lab | 标题、段落（可加多段）、照片（可传多张，两张以上自动淡入淡出轮播） |
| Research Areas | 每张卡片可选图标、改标题和介绍；勾选 Hide this card 可暂时隐藏；卡片多了会自动换行 |
| 数据条 | Numbers strip：数字、后缀、文字都可改，可增删；清空就不显示 |
| Software & Tools、团队、Latest News 三个区块 | 不用单独编辑，自动取自对应栏目 |
| 各页面顶部标题和介绍 | Page titles |

### Team Members

- **Principal Investigator**：照片、姓名（大标题）、Title、Bio、Education、Email、Profile URL。
- **Groups**：分组可以自由增删和改名（比如加一个 Collaborators、删掉 Postdoctoral Fellows），也可以临时隐藏。每组里可以增删成员，每人有照片、姓名、Title（可留空）、简介、个人主页链接。
  - 填了链接的成员，点姓名或照片会跳到他的主页。
  - 勾选 Show on home page 的成员会显示在首页，只取前两位。首页显示姓名和所在分组。
- **Alumni**：姓名、Role in lab、Years、Current position（可留空，留空就不显示）。

### Software & Tools

每个软件包一条，外层列表页和介绍页都从这一条读取：

- 名称、Tagline、Tags（小标签，可增删）、图片（可选，不传就不留图片位置）。
- 三个按钮（Launch interface、GitHub、Documentation）：各自可以填链接、勾选是否显示。显示但没填链接的按钮会变灰、点不了。
- Overview：段落之间空一行即可分段。
- Key features、Installation steps、Related publications：都可以增删条目。没有条目时对应区块自动隐藏。
- Workflow：可以整块隐藏，或上传一张或多张流程图。
- How to cite：留空则不显示。
- 勾选 Introduction page is ready 才开放介绍页，否则显示 “Introduction coming soon”。

### Publications

**单篇添加**：在 Publications 栏目里新增一条，填标题、作者、期刊、年份（PMID、DOI、PDF 可选）。作者里的 “Zhang L” 会自动加粗。

**批量导入（CSV 或 Excel）**：
1. 按 `scripts/publications_template.csv` 的表头准备表格：`title, authors, journal, year, pmid, doi, pdf`。表头大小写不敏感，常见的别名（如 Publication Year、Article Title、DOI 链接）也能识别。
2. 在后台的媒体库（Media）里打开 **Publication imports**，上传表格（可一次传多个）。
3. 点该媒体库里的 **Import publications from these files** 按钮，选择：
   - Add to the current list：追加，和现有论文重复的（DOI、PMID 或标题相同）会自动跳过；
   - Replace the whole list：用表格内容替换全部论文。
4. 后台会启动一个 GitHub Actions 任务，大约一分钟后完成。导入过的表格会移到 `imports/done/`，网站随后更新。

### News & Events

- **Events**（活动轮播）：照片、标题、日期、时间地点、简介、链接（可选）。日期在今天之后的自动标 “Upcoming”。照片用 16:9 横图。
- **News**（新闻表格）：标题、年份、月份（下拉选择）、简介，可选一个小标签（比如 Award）和链接。按年月自动倒序，首页显示最新 4 条。

改错了也不用担心：每次保存都是一次 Git 提交，可以在 GitHub 仓库的历史记录里找到旧版本恢复。

## 四、本地预览（可选）

网站在打开时用 `fetch` 读取 `data/` 里的文件，所以直接双击 `index.html` 打不开内容，要起一个本地服务器：

```bash
cd lab-website
python3 -m http.server 8000
```

然后在浏览器打开 http://localhost:8000 。
