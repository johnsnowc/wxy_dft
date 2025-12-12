#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""简化版PubChem爬虫 - 单个分子完整查询示例"""

import requests
import json
from urllib.parse import quote

def get_molecule_data(smiles):
    """获取单个分子的完整信息"""

    print(f"查询SMILES: {smiles}")
    print("-" * 60)

    # Step 1: 获取CID
    print("步骤1: 获取CID...")
    url_cid = f"https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/smiles/{quote(smiles)}/cids/JSON"
    response = requests.get(url_cid, timeout=10)
    cid = response.json()['IdentifierList']['CID'][0]
    print(f"  ✓ CID: {cid}")

    # Step 2: 获取基本属性
    print("\n步骤2: 获取分子属性...")
    properties = [
        'MolecularFormula',
        'MolecularWeight',
        'CanonicalSMILES',
        'InChI',
        'InChIKey',
        'IUPACName',
        'XLogP',
        'ExactMass',
        'TPSA',               # Topological Polar Surface Area
        'Complexity',
        'Charge',
        'HBondDonorCount',
        'HBondAcceptorCount',
        'RotatableBondCount',
        'HeavyAtomCount'
    ]

    prop_str = ','.join(properties)
    url_props = f"https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/cid/{cid}/property/{prop_str}/JSON"
    response = requests.get(url_props, timeout=10)
    props_data = response.json()['PropertyTable']['Properties'][0]

    print(f"  ✓ 分子式: {props_data.get('MolecularFormula', 'N/A')}")
    print(f"  ✓ 分子量: {props_data.get('MolecularWeight', 'N/A')}")
    print(f"  ✓ IUPAC名称: {props_data.get('IUPACName', 'N/A')}")
    print(f"  ✓ TPSA: {props_data.get('TPSA', 'N/A')}")
    print(f"  ✓ LogP: {props_data.get('XLogP', 'N/A')}")
    print(f"  ✓ 氢键供体数: {props_data.get('HBondDonorCount', 'N/A')}")
    print(f"  ✓ 氢键受体数: {props_data.get('HBondAcceptorCount', 'N/A')}")

    # Step 3: 获取同义词
    print("\n步骤3: 获取同义词...")
    url_syn = f"https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/cid/{cid}/synonyms/JSON"
    try:
        response = requests.get(url_syn, timeout=10)
        synonyms = response.json()['InformationList']['Information'][0]['Synonym'][:10]
        print(f"  ✓ 找到 {len(synonyms)} 个同义词")
        for i, syn in enumerate(synonyms[:5], 1):
            print(f"    {i}. {syn}")
    except Exception as e:
        synonyms = []
        print(f"  ⚠ 获取同义词失败: {e}")

    # 组装完整数据
    result = {
        'CID': cid,
        'SMILES': smiles,
        'properties': props_data,
        'synonyms': synonyms
    }

    return result


if __name__ == '__main__':
    # 测试几个分子
    test_molecules = [
        ("CCO", "乙醇"),
        ("CC(=O)O", "乙酸"),
        ("CC(=O)OC1=CC=CC=C1C(=O)O", "阿司匹林"),
    ]

    all_results = []

    for smiles, name in test_molecules:
        print("\n" + "=" * 60)
        print(f"查询: {name}")
        print("=" * 60)

        try:
            result = get_molecule_data(smiles)
            all_results.append(result)
            print("\n✓ 查询成功!")
        except Exception as e:
            print(f"\n✗ 查询失败: {e}")

        print()

    # 保存结果
    output_file = "molecule_data.json"
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(all_results, f, ensure_ascii=False, indent=2)

    print("=" * 60)
    print(f"完成! 共查询 {len(all_results)} 个分子")
    print(f"结果已保存到: {output_file}")
    print("=" * 60)
