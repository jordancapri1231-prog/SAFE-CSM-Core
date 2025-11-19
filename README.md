# SAFE-CSM — Core Edition
SAFE-CSM Core Edition is the foundational SAFE-layer evaluation module used to observe contextual drift (Δφ) and stability behavior in external output signals.  
This repository provides the simplest, model-agnostic demonstration of SAFE-CSM without any adaptive control, learning, or internal inspection.

---

# English

## Overview
SAFE-CSM Core Edition provides:
- Baseline evaluation of contextual phase drift (Δφ)  
- External-only observation (no access to model internals)  
- Lightweight, SAFE-compliant stability assessment  
- Demonstration of Δφ measurement and stability scoring  
- A minimal, interpretable implementation for research and replication  

This edition **does not** include:
- Reinforcement loops  
- Adaptive feedback or tuning  
- Cognitive models or internal structure  
- LLM-specific components  
- Industrial signal extensions  

It represents only the **initial evaluation layer** of SAFE-CSM.

## Contents
- `CSM_SAFE_demo.py`  
- `CSM_SAFE_demo.txt`  
- `CSM_SAFE_Report_v3.txt`  
- `CSM_SAFE_metadata.txt`  
- `LICENSE_SAFE.txt`  
- Figure  
  - `CSM_output_plot.png`  

## Related Projects
- SAFE-CSM (LLM Edition)  
- SAFE-CSM (Industry Edition)

## Citation (OSF DOI)
Please cite the OSF DOI for reproduction and academic use:  
**[10.17605/OSF.IO/4RMZ7]**

---

# 日本語 / Japanese

## 概要
SAFE-CSM Core Edition は、文脈出力に生じる  
**位相差（Δφ）・安定性挙動の初期評価** を行うための  
SAFE 層・外部観測専用のモジュールです。

内部構造へのアクセスや学習は行わず、  
外部出力のみに基づいて安定性を評価します。

## 含まれるファイル
- `CSM_SAFE_demo.py`（デモコード）  
- `CSM_SAFE_demo.txt`（説明）  
- `CSM_SAFE_Report_v3.txt`（SAFEレポート）  
- `CSM_SAFE_metadata.txt`（メタデータ）  
- `LICENSE_SAFE.txt`（ライセンス）  
- 図（1つ）  
  - `CSM_output_plot.png`  

## 関連プロジェクト
- SAFE-CSM（LLM版）  
- SAFE-CSM（産業版）

## 引用（OSF DOI）
学術利用に際しては、以下の DOI をご使用ください：  
**［10.17605/OSF.IO/4RMZ7］**

---

# Additional Notes / 追加情報

## English
This repository contains **only the SAFE-layer early evaluation module**.  
Full operational SAFE-CSM implementations (multi-factor, LLM-integrated, or industrial-grade versions) exist separately as **NDA-protected, non-public codebases**.

Researchers interested in contextual drift analysis, stability evaluation,  
AI safety, or external-phase measurement are welcome to contact us  
for SAFE-layer information exchange or joint evaluation.

## 日本語
本リポジトリに含まれるのは、**SAFE 層の初期評価モジュールのみ**です。  
実運用向け SAFE-CSM（多因子版／LLM統合版／産業版）は  
NDA 前提の非公開実装として別途存在します。

文脈ドリフト解析・安定性評価・AI安全性・外部位相計測に  
関心のある研究者・企業の方は、SAFE 層の範囲での  
情報交換・共同検証をご相談ください。

## Contact
Research & technical inquiries:  
jordan.capri.1231@gmail.com

Main Hub:
https://github.com/jordancapri1231-prog/SAFE-CSM

