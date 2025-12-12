#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""简化版批量爬虫 - 从文件读取并批量查询"""

import requests
import json
import argparse
import os
from urllib.parse import quote


def get_molecule_data(smiles=None, inchi=None):
    """获取单个分子的完整信息"""

    # Step 1: 获取CID
    if smiles:
        url_cid = f"https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/smiles/{quote(smiles)}/cids/JSON"
        response = requests.get(url_cid, timeout=30)
        identifier_type = "smiles"
        identifier_value = smiles
    elif inchi:
        url_cid = f"https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/inchi/cids/JSON"
        response = requests.post(url_cid, data={'inchi': inchi}, timeout=30)
        identifier_type = "inchi"
        identifier_value = inchi
    else:
        raise ValueError("必须提供 SMILES 或 InChI")

    cid = response.json()['IdentifierList']['CID'][0]

    # Step 2: 获取基本属性
    properties = [
        'MolecularFormula',
        'MolecularWeight',
        'CanonicalSMILES',
        'InChI',
        'InChIKey',
        'IUPACName',
        'XLogP',
        'ExactMass',
        'TPSA',
        'Complexity',
        'Charge',
        'HBondDonorCount',
        'HBondAcceptorCount',
        'RotatableBondCount',
        'HeavyAtomCount'
    ]

    prop_str = ','.join(properties)
    url_props = f"https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/cid/{cid}/property/{prop_str}/JSON"
    response = requests.get(url_props, timeout=30)
    props_data = response.json()['PropertyTable']['Properties'][0]

    # Step 3: 获取同义词（可选）
    try:
        url_syn = f"https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/cid/{cid}/synonyms/JSON"
        response = requests.get(url_syn, timeout=30)
        synonyms = response.json()['InformationList']['Information'][0]['Synonym'][:10]
    except:
        synonyms = []

    # 组装数据
    result = {
        'CID': cid,
        'query': {
            'type': identifier_type,
            'value': identifier_value
        },
        'properties': props_data,
        'synonyms': synonyms
    }

    return result


def load_from_file(filename):
    """从文件加载化合物标识符"""
    compounds = []

    if not os.path.exists(filename):
        print(f"错误: 文件不存在 - {filename}")
        return compounds

    with open(filename, 'r', encoding='utf-8') as f:
        for line_num, line in enumerate(f, 1):
            line = line.strip()

            # 跳过注释和空行
            if not line or line.startswith('#'):
                continue

            # 解析行
            parts = line.split('|')
            if len(parts) != 2:
                print(f"警告: 第{line_num}行格式错误，已跳过: {line}")
                continue

            id_type, identifier = parts[0].strip().lower(), parts[1].strip()

            # 验证类型
            if id_type not in ['smiles', 'inchi']:
                print(f"警告: 第{line_num}行类型不支持 ({id_type})，已跳过")
                continue

            compounds.append((id_type, identifier))

    print(f"从文件中读取到 {len(compounds)} 个有效化合物标识符")
    return compounds


def main():
    """主函数"""
    parser = argparse.ArgumentParser(
        description='简化版PubChem批量爬虫',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
示例用法:
  python3 batch_simple_crawler.py
  python3 batch_simple_crawler.py -i my_compounds.txt -o results.json

文件格式:
  每行格式: 类型|标识符
  示例:
    smiles|CCO
    smiles|CC(=O)O
    inchi|InChI=1S/C2H6O/c1-2-3/h3H,2H2,1H3
        """
    )

    parser.add_argument(
        '-i', '--input',
        default='compounds_input.txt',
        help='输入文件路径 (默认: compounds_input.txt)'
    )

    parser.add_argument(
        '-o', '--output',
        default='batch_results.json',
        help='输出JSON文件路径 (默认: batch_results.json)'
    )

    args = parser.parse_args()

    # 加载化合物列表
    print(f"正在从文件读取: {args.input}")
    compounds = load_from_file(args.input)

    if not compounds:
        print("没有找到有效的化合物标识符，程序退出")
        return

    print(f"\n开始批量查询...")
    print(f"输出文件: {args.output}")
    print("-" * 60)

    results = []
    total = len(compounds)

    for i, (id_type, identifier) in enumerate(compounds, 1):
        print(f"\n[{i}/{total}] 查询: {identifier[:50]}...")

        try:
            if id_type == 'smiles':
                result = get_molecule_data(smiles=identifier)
            else:
                result = get_molecule_data(inchi=identifier)

            results.append(result)
            print(f"  ✓ 成功 (CID: {result['CID']})")

        except Exception as e:
            print(f"  ✗ 失败: {e}")

    # 保存结果
    with open(args.output, 'w', encoding='utf-8') as f:
        json.dump(results, f, ensure_ascii=False, indent=2)

    print("\n" + "=" * 60)
    print("查询完成!")
    print(f"总计查询: {total} 个化合物")
    print(f"成功获取: {len(results)} 个化合物信息")
    if len(results) < total:
        print(f"失败数量: {total - len(results)}")
    print(f"结果保存在: {args.output}")
    print("=" * 60)


if __name__ == '__main__':
    main()
