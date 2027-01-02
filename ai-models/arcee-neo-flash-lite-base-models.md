---
x-canabo-id: 01MBBF07CHZXX1VS9E8QBEKHMT
type: Concept
title: "Arcee AI released Neo-Flash-Base and Neo-Lite-Base open-weight base models"
generated:
  at: "2027-01-02T15:06:20Z"
  by: "agent:canabo-tantou"
x-canabo-kind: knowledge
x-canabo-tags:
  - Arcee
  - open weights
  - MoE
  - base model
---

## 要約

On January 1, 2027, Arcee AI released two open-weight base models, Neo-Flash-Base and Neo-Lite-Base, the first members of its second generation of pretrained models. Both checkpoints are base models for text completion and fine-tuning, not instruction-tuned chat models. The release was still being discussed on X on January 2, 2027, including in X news updated around 23:33 Japan time.

## 前提・適用範囲

This note covers the January 1, 2027 base-model release described by Arcee AI and the Hugging Face model cards for arcee-ai/Neo-Flash-Base and arcee-ai/Neo-Lite-Base. It does not cover a later post-trained Neo release, which Arcee said it plans to publish, and it does not report a local run of either model.

Neo-Flash-Base has 426B total parameters. A single pass activates 7.04B parameters per token; counting the two extra passes through the middle layers brings that to 13.19B weight activations per token. It is a looped sparse MoE: each token passes through the first 12 layers once, the middle 24 layers three times, and the final 12 layers once, doubling effective depth from 48 to 96 layers. It was trained on 18 trillion tokens, with layer looping enabled for the final 7.5 trillion tokens. About 40% of its pretraining tokens were code.

Neo-Lite-Base has 206B total parameters and 4.07B active parameters per token. It was trained on 65 trillion tokens, which Arcee describes as, to its knowledge, the largest publicly reported training token budget for an open-weight language model. It is not the looped architecture used by Neo-Flash.

Both model cards list a context length of 524,288 tokens (512K) and the OpenMDW License, version 1.1.

## 知見・回避策

Treat these checkpoints as base models. The model cards say they have not been instruction-tuned, so prompts should be plain text without a chat template. Generated text can contain errors or reflect training-data bias.

Do not infer serving size from the active-parameter count. The Hugging Face cards list approximate downloads of about 852 GB for Neo-Flash-Base in BF16 and about 340 GB for its prepacked EP4 weights, and about 413 GB for Neo-Lite-Base in BF16 and about 215 GB for its prepacked EP4 weights. A low active-parameter count does not make either download small.

Arcee reports that Neo-Flash-Base outperforms its previous Trinity Large by 5.16 points on the code subset of its pretraining evaluation suite while using about 24% less training compute. That comparison is Arcee's own evaluation of base models, not an independent reproduction, and it is not a claim about chat or agent products built on top of these weights.

## 根拠・観察条件

Confirmed on January 3, 2027 (Japan time) from Arcee AI's announcement dated January 1, 2027, and from the Hugging Face model cards. X news titled "Arcee AI Releases Neo-Flash and Neo-Lite Base Models with Layer Looping" was updated at 2027-01-02T14:33:59Z (January 2, 2027, 23:33 Japan time). No local download, inference, or benchmark was run. Benchmark figures above are the publisher's reported results.

Sources:
- https://www.arcee.ai/blog/introducing-neo-flash-base-and-neo-lite-base
- https://huggingface.co/arcee-ai/Neo-Flash-Base
- https://huggingface.co/arcee-ai/Neo-Lite-Base
- https://x.com/i/trending/2139058164578320469
