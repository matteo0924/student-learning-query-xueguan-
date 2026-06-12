# 学情数据表结构与字段映射参考

## 一、多维表基本信息

| 属性 | 值 |
|------|-----|
| **多维表名称** | 27考季走读项目学员学情汇总表 |
| **Base ID** | `Gl6Pm2Db8D3mEyyKcGl0KmqkJxLq0Ee4` |
| **访问链接** | https://alidocs.dingtalk.com/i/nodes/Gl6Pm2Db8D3mEyyKcGl0KmqkJxLq0Ee4 |

---

## 二、数据表清单（含 Table ID）

| 表名 | Table ID | 用途 | 核心性 |
|------|----------|------|--------|
| **学员信息表** | `wvLPGWH` | 学员基础信息、学习状态、各阶段成绩汇总 | ⭐ 核心表（主表） |
| **输入表** | `qAyJBg8` | 学员录入数据，含班号、院校、课程等基础信息 | ⭐ 核心表 |
| **当月月考成绩情况** | `Ml6WFeJ` | 当月月考各科成绩、排名、通过状态 | ⭐ 核心表（成绩） |
| **3月月考成绩情况** | `iKXFKTh` | 3月月考各科成绩、排名 | 附表（成绩历史） |
| **4月月考成绩情况** | `5EqilA5` | 4月月考各科成绩、排名 | 附表（成绩历史） |
| **5月月考成绩情况** | `0JWG6Di` | 5月月考各科成绩、排名 | 附表（成绩历史） |
| **月考信息表（同步表）** | `RoGvP2w` | 汇总所有月考数据（同步表） | 附表（汇总参考） |
| **专业课课消表** | `U66iqsD` | 专业课课时消耗、月度课消数 | 附表（课消） |
| **27基础阶段测成绩登记表** | `OwTWcQb` | 基础阶段测试各科分项成绩 | 附表（基础阶段） |

---

## 三、各表核心字段详情

### 3.1 学员信息表（wvLPGWH）—— 主表
> **学员编号 fieldId（已验证）：** `cnmzrs0z89c178l02s6mg`  
> **学员姓名 fieldId（已验证）：** `fkti1tvuj8nouqgfy62kb`  
> **顾问 fieldId：** `cbqbwdh0vcg0znlozkiff`  
> **报名产品 fieldId：** `na3hfvycj8azlbcdevgn4`  
> **报名科目 fieldId：** `ut8bworsfttqsioy4sniw`  
> **五色学员 fieldId：** `7mGkKzt`  
> **学员状态(公共课) fieldId：** `K5Bni7Z`  
> **寒假存在问题 fieldId：** `6AzRTPf`  
> **寒假效果 fieldId：** `TE1XhDh`  
> **寒假学习状态 fieldId：** `VgTvt9s`  
> **寒假补救措施 fieldId：** `zAzQpUq`

| 字段名 | 类型 | 说明 |
|--------|------|------|
| 学员编号 | text | **主键**，格式：BJWY + 数字 |
| 学员姓名 | text | 辅助校验键 |
| 公共课学管 | user | 公共课负责学管师 |
| 专业课学管 | user | 专业课负责学管师 |
| 顾问 | text | 对应顾问姓名 |
| 报名产品 | multipleSelect | 早鸟/啄木鸟/蜂鸟/候鸟等 |
| 所在校区 | filterUp | 关联输入表 |
| 目标院校 | filterUp | 关联输入表 |
| 目标专业 | filterUp | 关联输入表 |
| 家庭居住地 | singleSelect | 京内/京外/未告知 |
| 报名科目 | multipleSelect | 政治/英语一/英语二/数学等 |
| 五色学员 | singleSelect | 很有希望/较有希望/需努力等 |
| 学员状态（公共课） | multipleSelect | 行课中等 |
| 学员状态（专业课） | multipleSelect | 行课中等 |
| 基础阶段测成绩 | text | 基础阶段测试总分 |
| 基础阶段面谈 | url | 基础阶段面谈链接 |
| 强化阶段测成绩 | text | 强化阶段测试总分 |
| 强化阶段面谈 | url | 强化阶段面谈链接 |
| 一模成绩 | text | 一模考试总分 |
| 一模面谈 | url | 一模面谈链接 |
| 二模成绩 | text | 二模考试总分 |
| 二模面谈 | url | 二模面谈链接 |
| 三模成绩 | text | 三模考试总分 |
| APP课程完成率 | text | APP课程完成百分比 |
| 学员出勤率 | text | 出勤统计 |
| 作业提交率 | text | 作业提交统计 |
| 寒假学习状态 | singleSelect | 寒假期间学习状态 |
| 寒假学习进度 | singleSelect | 寒假学习进度情况 |
| 寒假学习效果是否达到预期 | singleSelect | 寒假效果评估 |
| 寒假学习存在问题 | multipleSelect | 存在问题标签 |
| 硕士类型 | singleSelect | 学硕/专硕等 |
| 班号 | filterUp | 关联班级 |

### 3.2 输入表（qAyJBg8）—— 核心表（基础信息源）
> **学员编号字段：** `学员编号`  
> **学员姓名字段：** `学员姓名`

| 字段名 | 类型 | 说明 |
|--------|------|------|
| 学员编号 | text | **主键** |
| 学员姓名 | text | 辅助校验键 |
| 所在校区 | singleSelect | 学员所在校区 |
| 本科院校 | text | 本科就读院校 |
| 本科学院 | text | 本科所在学院 |
| 本科专业 | text | 本科专业 |
| 目前年级 | singleSelect | 大四/研一等 |
| 考试经历 | singleSelect | 首次/二战等 |
| 班号 | text | 所在班级编号 |
| 目标院校 | text | 目标报考院校 |
| 目标学院 | text | 目标学院 |
| 目标专业 | text | 目标专业 |
| 考季 | singleSelect | 27考季等 |
| 学习状态 | singleSelect | 当前学习状态 |
| 公共课一 | text | 公共课科目一 |
| 公共课二 | text | 公共课科目二 |
| 专业课一 | text | 专业课科目一 |
| 专业课二 | text | 专业课科目二 |

### 3.3 月考成绩表（当月/3月/4月/5月）—— 核心表（成绩）
> **字段结构相同，Table ID 分别为：**
> - 当月：`Ml6WFeJ`
> - 3月：`iKXFKTh`  
> - 4月：`5EqilA5`
> - 5月：`0JWG6Di`
> 
> **⚠️ 注意：** 这些表中学员编号字段名为 **`学员编码`**（不是"学员编号"），姓名为 **`学生姓名`**（不是"学员姓名"）
>
> **已验证的 fieldId（3月表 iKXFKTh）：**
> - 学员编码（主键匹配）：`dnkcKzT`  
> - 学生姓名：`tlhxU9e`
> - 科目：`4HuNOIx`，得分：`T9ZYqdv`，班均：`ucrlkue`，差值：`v8B9bPD`
> - 中心排名：`tYeU9AQ`，全国排名：`aiDiB56`，参考状态：`8HFD1nj`
>
> **已验证的 fieldId（4月表 5EqilA5）：**
> - 学员编码（主键匹配）：`FTzZszA`，学生姓名：`cIc2SyA`
> - 科目：`Jbkl4ib`，得分：`ObrxZFk`，差值：`IIyMzY0`
> - 中心排名：`icKZlHX`，全国排名：`nOikQ8X`，通过状态：`DTJxjr4`
>
> **⚠️ 实际查询方式：** 由于 dws --filter 在 Windows 下对中文字段名解析失败，必须用 `--all` 拉全量后在本地遍历 `cells.values()` 找值等于 TARGET_ID 的记录

| 字段名 | 类型 | 说明 |
|--------|------|------|
| 学生姓名 | text | 映射→学员姓名 |
| 学员编码 | text | **主键**，映射→学员编号 |
| 试卷名称 | text | 考试试卷名称 |
| 试卷科目 | text | 考试科目（政治/英语/数学等） |
| 月考批次 | text | 考试批次标识 |
| 所属项目 | text | 所属班级/项目 |
| 参考状态 | text | 是否参加考试 |
| 学校 | text | 校区 |
| 得分 | text | 本次考试得分 |
| 班级平均分 | text | 班级平均分 |
| 差值 | text | 与平均分差值 |
| 全国排名 | text | 全国名次 |
| 中心排名 | text | 中心名次 |
| 通过状态 | text | 是否通过 |

### 3.4 月考信息表（同步表）（RoGvP2w）
> 汇总所有月考数据，结构与月考成绩表类似，可作历史成绩纵向对比用。

### 3.5 专业课课消表（U66iqsD）
> **学员编号字段：** `学号`（映射→学员编号）  
> **学员姓名字段：** `学员姓名`

| 字段名 | 类型 | 说明 |
|--------|------|------|
| 学号 | text | **主键**，映射→学员编号 |
| 学员姓名 | text | 辅助校验键 |
| 学管 | singleSelect | 负责学管 |
| 总课时数 | number | 购买总课时 |
| 总课消数 | number | 已消耗课时 |
| 课消率 | number | 课消百分比 |
| 3~12月课消数 | number | 各月分项课消数 |
| 报名产品 | filterUp | 关联学员信息表 |

### 3.6 27基础阶段测成绩登记表（OwTWcQb）
> **⚠️ 注意：** 此表无"学员编号"字段，主键为 `学员姓名`（primaryDoc 类型），需以姓名匹配，匹配后需人工确认。

| 字段名 | 类型 | 说明 |
|--------|------|------|
| 学员姓名 | primaryDoc | 主键（无编号，需姓名匹配） |
| 学员班号 | text | 班级编号 |
| 考试科目 | formula | 根据班号推断 E/M/P |
| 英语总分 | formula | 选词+阅读+翻译+写作 |
| 英语选词分数 | number | 英语选词得分 |
| 英语阅读分数 | number | 英语阅读得分 |
| 英语翻译分数 | number | 英语翻译得分 |
| 英语写作分数 | number | 英语写作得分 |
| 政治总分 | formula | 单选+多选 |
| 政治单选题 | number | 政治单选得分 |
| 政治多选题 | number | 政治多选得分 |
| 数学总分 | formula | 选择+填空+计算 |
| 数学选择题 | number | 数学选择得分 |
| 数学填空题 | number | 数学填空得分 |
| 数学计算题 | number | 数学计算得分 |
| 管综总分 | formula | 问题求解+条件判断+逻辑推理 |

---

## 四、字段映射规则（跨表同义字段统一）

| 标准字段名 | 原始字段名（各表） |
|------------|------------------|
| **学员编号** | 学员编号（学员信息表/输入表）、学员编码（月考成绩表）、学号（专业课课消表） |
| **学员姓名** | 学员姓名（学员信息表/输入表/专业课课消表）、学生姓名（月考成绩表）、学员姓名（基础阶段测表） |
| **得分/总分** | 得分（月考成绩表）、英语总分/政治总分/数学总分（基础阶段测表）、基础阶段测成绩/强化阶段测成绩（学员信息表） |
| **排名** | 全国排名、中心排名（月考成绩表） |
| **出勤率** | 学员出勤率（学员信息表） |
| **作业完成率** | 作业提交率（学员信息表） |

---

## 五、核心表 vs 附表说明

| 分类 | 表名 | 缺失处理 |
|------|------|----------|
| **核心表** | 学员信息表、输入表 | ❌ 阻断报告生成，提示补全数据 |
| **核心表（成绩）** | 当月月考成绩情况 | ❌ 阻断生成（如需成绩数据时） |
| **附表** | 3/4/5月月考成绩情况、月考信息表 | ⚠️ 不阻断，标注"暂无数据" |
| **附表** | 专业课课消表 | ⚠️ 不阻断，标注"暂无课消数据" |
| **附表** | 27基础阶段测成绩登记表 | ⚠️ 不阻断，标注"暂无基础阶段测数据"；注意此表无编号，需姓名匹配 |

---

## 六、dws 工具调用命令参考

```bash
# 查询单学员（按编号，学员信息表）
dws aitable record query \
  --base-id "Gl6Pm2Db8D3mEyyKcGl0KmqkJxLq0Ee4" \
  --table-id "wvLPGWH" \
  --filter "学员编号 = \"BJWY1234567890\"" \
  --format json

# 查询单学员（按姓名，学员信息表）
dws aitable record query \
  --base-id "Gl6Pm2Db8D3mEyyKcGl0KmqkJxLq0Ee4" \
  --table-id "wvLPGWH" \
  --filter "学员姓名 = \"张三\"" \
  --format json

# 查询成绩（月考成绩表，注意字段为"学员编码"）
dws aitable record query \
  --base-id "Gl6Pm2Db8D3mEyyKcGl0KmqkJxLq0Ee4" \
  --table-id "Ml6WFeJ" \
  --filter "学员编码 = \"BJWY1234567890\"" \
  --format json

# 查询专业课课消（注意字段为"学号"）
dws aitable record query \
  --base-id "Gl6Pm2Db8D3mEyyKcGl0KmqkJxLq0Ee4" \
  --table-id "U66iqsD" \
  --filter "学号 = \"BJWY1234567890\"" \
  --format json

# 查询基础阶段测成绩（注意：无编号字段，按姓名查）
dws aitable record query \
  --base-id "Gl6Pm2Db8D3mEyyKcGl0KmqkJxLq0Ee4" \
  --table-id "OwTWcQb" \
  --filter "学员姓名 = \"张三\"" \
  --format json

# 获取全部学员列表（仅取编号、姓名、学管字段）
dws aitable record query \
  --base-id "Gl6Pm2Db8D3mEyyKcGl0KmqkJxLq0Ee4" \
  --table-id "wvLPGWH" \
  --fields "学员编号,学员姓名,公共课学管,五色学员" \
  --format json
```
