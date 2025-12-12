# PubChem分子信息爬虫

这是一个用于从PubChem数据库获取分子信息的Python爬虫脚本。

## 功能特点

- ✅ 支持通过SMILES或InChI查询分子
- ✅ 获取基本信息（分子式、分子量、IUPAC名称等）
- ✅ 获取结构信息（SMILES、InChI、InChIKey等）
- ✅ 获取物理化学性质（LogP、TPSA、氢键供体/受体数等）
- ✅ 获取化合物同义词
- ✅ 支持单个查询和批量查询
- ✅ 简单易用，稳定可靠
- ✅ 结果以JSON格式保存

## 依赖安装

在macOS上使用以下命令安装依赖：

```bash
pip3 install requests
```

## 快速开始

### 1. 单个分子查询（推荐新手）

最简单的方式，适合快速查询少量分子：

```bash
python3 simple_crawler.py
```

**特点**：
- ✅ 直接运行即可查询示例分子
- ✅ 清晰的进度显示
- ✅ 获取包括TPSA在内的所有属性
- ✅ 结果保存在 `molecule_data.json`

**自定义查询**：编辑 `simple_crawler.py` 文件，修改分子列表：

```python
test_molecules = [
    ("CCO", "乙醇"),
    ("CC(=O)O", "乙酸"),
    ("你的SMILES", "分子名称"),
]
```

### 2. 批量查询（从文件读取）

适合查询大量分子：

```bash
python3 batch_simple_crawler.py -i compounds_input.txt -o results.json
```

**命令行参数**：
- `-i`: 输入文件路径（默认：compounds_input.txt）
- `-o`: 输出文件路径（默认：batch_results.json）

**输入文件格式** (`compounds_input.txt`)：
```
# 每行格式: 类型|标识符
# 以#开头的行是注释，会被忽略
smiles|CCO
smiles|CC(=O)O
inchi|InChI=1S/C2H6O/c1-2-3/h3H,2H2,1H3
```

## 完整使用示例

### 示例1: 快速查询

```bash
# 1. 安装依赖
pip3 install requests

# 2. 直接运行示例查询
python3 simple_crawler.py

# 3. 查看结果
cat molecule_data.json
```

### 示例2: 批量查询

```bash
# 1. 编辑输入文件，添加你要查询的分子
nano compounds_input.txt

# 2. 运行批量查询
python3 batch_simple_crawler.py -i compounds_input.txt -o my_results.json

# 3. 查看结果
cat my_results.json
```

### 实际运行结果示例

```bash
$ python3 simple_crawler.py

============================================================
查询: 乙醇
============================================================
查询SMILES: CCO
步骤1: 获取CID...
  ✓ CID: 702

步骤2: 获取分子属性...
  ✓ 分子式: C2H6O
  ✓ 分子量: 46.07
  ✓ IUPAC名称: ethanol
  ✓ TPSA: 20.2
  ✓ LogP: -0.1
  ✓ 氢键供体数: 1
  ✓ 氢键受体数: 1

步骤3: 获取同义词...
  ✓ 找到 10 个同义词

✓ 查询成功!
```

## 输出格式

结果以JSON格式保存，包含完整的分子信息：

```json
{
  "CID": 702,
  "query": {
    "type": "smiles",
    "value": "CCO"
  },
  "properties": {
    "CID": 702,
    "MolecularFormula": "C2H6O",
    "MolecularWeight": "46.07",
    "InChI": "InChI=1S/C2H6O/c1-2-3/h3H,2H2,1H3",
    "InChIKey": "LFQSCWFLJHTTHZ-UHFFFAOYSA-N",
    "IUPACName": "ethanol",
    "XLogP": -0.1,
    "ExactMass": "46.041864811",
    "TPSA": 20.2,
    "Complexity": 2,
    "Charge": 0,
    "HBondDonorCount": 1,
    "HBondAcceptorCount": 1,
    "RotatableBondCount": 0,
    "HeavyAtomCount": 3
  },
  "synonyms": ["ethanol", "ethyl alcohol", "alcohol", ...]
}
```

## 可获取的属性

### 基本信息
- **MolecularFormula**: 分子式
- **MolecularWeight**: 分子量
- **IUPACName**: IUPAC命名
- **CID**: PubChem化合物ID

### 结构信息
- **CanonicalSMILES**: 标准SMILES
- **InChI**: 国际化合物标识
- **InChIKey**: InChI键值

### 物理化学性质
- **XLogP**: 辛醇-水分配系数
- **ExactMass**: 精确质量
- **TPSA**: 拓扑极性表面积 ⭐
- **Complexity**: 复杂度
- **Charge**: 电荷
- **HBondDonorCount**: 氢键供体数
- **HBondAcceptorCount**: 氢键受体数
- **RotatableBondCount**: 可旋转键数
- **HeavyAtomCount**: 重原子数

### 其他信息
- **Synonyms**: 同义词列表（包括常用名、CAS号等）

## 提供的文件

| 文件名 | 用途 | 推荐场景 |
|--------|------|----------|
| `simple_crawler.py` | 单个分子查询 | ⭐ 快速查询少量分子 |
| `batch_simple_crawler.py` | 批量查询工具 | 从文件读取大量分子 |
| `compounds_input.txt` | 批量输入示例 | 批量查询的输入文件模板 |
| `README_CRAWLER.md` | 使用文档 | 本文档 |

## 常用分子SMILES示例

- **乙醇**: `CCO`
- **乙酸**: `CC(=O)O`
- **阿司匹林**: `CC(=O)OC1=CC=CC=C1C(=O)O`
- **咖啡因**: `CN1C=NC2=C1C(=O)N(C(=O)N2C)C`
- **苯**: `C1=CC=CC=C1`
- **葡萄糖**: `C(C1C(C(C(C(O1)O)O)O)O)O`
- **水杨酸**: `C1=CC=C(C(=C1)C(=O)O)O`

## 注意事项

1. **macOS用户**: 使用 `pip3` 和 `python3` 命令，不是 `pip` 和 `python`
2. **网络要求**: 需要稳定的网络连接访问PubChem API
3. **请求频率**: 脚本会自动处理请求频率，无需手动设置
4. **数据准确性**: 结果来自PubChem官方数据库
5. **超时设置**: 默认超时30秒，适合大多数情况

## 常见问题

### Q: 命令提示 "command not found: pip"？
**A**: macOS上应使用 `pip3` 而不是 `pip`，同样使用 `python3` 而不是 `python`。

### Q: 查询失败怎么办？
**A**:
- 检查网络连接是否稳定
- 确认SMILES/InChI格式正确
- 查看错误信息，可能是分子在PubChem中不存在
- 尝试使用其他标识符格式

### Q: TPSA等属性显示为空或null？
**A**: 某些分子可能在PubChem中缺少部分属性数据，这是正常的。如果是网络问题导致，重新运行脚本通常可以解决。

### Q: 可以查询哪些类型的标识符？
**A**: 目前支持SMILES和InChI两种格式。这两种格式涵盖了绝大多数使用场景。

### Q: 批量查询时部分分子失败怎么办？
**A**: 脚本会继续处理剩余分子，成功的结果会保存到输出文件中。失败的分子会在终端显示错误信息。

### Q: 可以查询多少个分子？
**A**: 理论上没有数量限制，但建议一次查询不超过100个。大量查询建议分批进行。

### Q: 结果文件太大怎么办？
**A**: 可以修改脚本中的 `synonyms` 获取数量，或者不获取同义词来减小文件大小。

## 高级用法

### 自定义属性获取

如果你只需要特定的属性，可以编辑脚本中的 `properties` 列表：

```python
properties = [
    'MolecularFormula',
    'MolecularWeight',
    'TPSA',  # 只获取你需要的属性
]
```

### 在Python代码中使用

```python
import requests
from urllib.parse import quote

# 查询乙醇
smiles = "CCO"
url = f"https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/smiles/{quote(smiles)}/cids/JSON"
response = requests.get(url, timeout=30)
cid = response.json()['IdentifierList']['CID'][0]
print(f"乙醇的CID: {cid}")
```

## 故障排除

### 问题：SSL警告信息
```
NotOpenSSLWarning: urllib3 v2 only supports OpenSSL 1.1.1+
```
**解决**: 这只是警告，不影响使用，可以忽略。

### 问题：超时错误
```
HTTPSConnectionPool: Read timed out
```
**解决**: 网络连接问题，稍后重试或检查网络连接。

### 问题：找不到化合物
```
KeyError: 'IdentifierList'
```
**解决**: SMILES/InChI格式错误，或该化合物不在PubChem数据库中。

## API参考

本脚本使用 PubChem REST API：

- **官方文档**: https://pubchemdocs.ncbi.nlm.nih.gov/pug-rest
- **API状态**: https://pubchem.ncbi.nlm.nih.gov/rest/pug/status/JSON
- **使用限制**: 建议请求间隔不少于0.2秒

## 更新日志

- **v1.0** (2024-12-12)
  - 提供单个分子查询功能
  - 提供批量查询功能
  - 支持SMILES和InChI输入
  - 获取完整的分子属性信息
  - JSON格式输出

## 许可和免责声明

- 本脚本仅用于学习和研究目的
- 数据来源于PubChem公共数据库
- 使用时请遵守PubChem的使用条款
- 作者不对数据准确性和使用后果负责

## 联系和反馈

如有问题或建议，欢迎反馈！
