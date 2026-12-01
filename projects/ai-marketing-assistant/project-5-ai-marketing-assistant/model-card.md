# MarketMate AI – Model Card

## 1. Model Overview

**Model Name:** MarketMate AI  
**Base Model:** Qwen2.5-0.5B  
**Fine-Tuning Technique:** LoRA (Low-Rank Adaptation)  
**Model Type:** Causal Language Model  
**Task:** Marketing Content Generation  
**Frameworks:** PyTorch, Transformers, PEFT and Gradio

MarketMate AI is a fine-tuned language model designed to assist with marketing content generation. It takes business information and marketing instructions as input and generates relevant marketing content.

The project explores how parameter-efficient fine-tuning can adapt an existing language model for a specialised task.

## 2. Intended Use

MarketMate AI is designed to help with:

- Instagram captions.
- Promotional content.
- Product descriptions.
- Marketing copy.
- Business promotions.
- Basic advertising content.

**Target Users:**
- Small business owners.
- Digital marketers.
- Content creators.
- Marketing students.

The generated content should be reviewed and edited before publication.

## 3. Base Model

The original pre-trained model used in this project is:

**Qwen/Qwen2.5-0.5B**

The base model provides general language generation capabilities. LoRA fine-tuning was applied to adapt it towards marketing-related tasks.

## 4. Fine-Tuning Methodology

MarketMate AI was fine-tuned using Low-Rank Adaptation (LoRA).

Instead of updating all the parameters of the original model, LoRA introduces smaller trainable matrices into selected model layers.

### LoRA Configuration

| Parameter | Value |
|---|---|
| Rank (r) | 8 |
| LoRA Alpha | 16 |
| Dropout | 0.05 |
| Target Modules | q_proj, v_proj |
| Task Type | Causal Language Modelling |
| Bias | None |

### Training Configuration

| Parameter | Value |
|---|---|
| Training Epochs | 3 |
| Batch Size | 2 |
| Gradient Accumulation Steps | 4 |
| Learning Rate | 0.0002 |
| Dataset Size | 20 examples |
| Training Steps | 9 |
| Final Training Loss | 2.8354 |

### Trainable Parameters

- Total Parameters: 494,573,440
- Trainable Parameters: 540,672
- Trainable Percentage: 0.1093%

The LoRA adapter was saved separately from the original base model.

## 5. Dataset Information

The training dataset contains 20 marketing-related examples.

**Dataset Format:** JSONL

Each example contains three fields:

- `instruction`: Describes the marketing task.
- `input`: Provides business or product information.
- `output`: Contains the expected marketing response.

The dataset is stored in:

`data/raw/marketmate_dataset.jsonl`

The dataset was used to teach the model marketing-specific response patterns.

## 6. Evaluation

The model is intended to be evaluated against its original base model using identical test prompts and generation settings.

Important evaluation criteria include:

1. Relevance – Does the response address the user's request?
2. Accuracy – Does the response avoid unsupported claims?
3. Instruction Following – Does it follow the requested task?
4. Response Quality – Is the output clear and readable?
5. Marketing Usefulness – Is the content practical for marketing purposes?

A final comparative evaluation has not yet been documented.

The training loss alone should not be interpreted as proof of improved model performance.

## 7. Limitations

MarketMate AI has several known limitations:

- The training dataset is relatively small.
- The model may generate repetitive content.
- Marketing responses may contain formatting issues.
- Generated information may be inaccurate.
- The model may not follow every instruction correctly.
- Performance on unseen marketing tasks has not been fully established.
- The model should not replace human marketing judgement.

## 8. Ethical Considerations

Users should review generated content before publishing it.

Potential risks include:

- Misleading promotional statements.
- Unsupported product claims.
- Biased or inappropriate marketing language.
- Accidental generation of inaccurate business information.

Users are responsible for ensuring that published content is truthful, appropriate and compliant with relevant advertising requirements.

## 9. Demo Interface

An interactive demonstration was developed using Gradio.

The interface allows users to:

1. Enter a marketing instruction.
2. Provide business information.
3. Generate marketing content.
4. View the model's response.

**Technology:** Gradio 6.31.0

## 10. Model Artifacts

The trained LoRA adapter is stored in:

`marketmate-lora-adapter/`

Important files include:

- `adapter_config.json`
- `adapter_model.safetensors`
- `tokenizer.json`
- `tokenizer_config.json`

## 11. Future Improvements

Potential future improvements include:

- Expanding the marketing dataset.
- Improving training data quality.
- Conducting systematic model evaluation.
- Comparing different LoRA configurations.
- Improving response formatting.
- Testing performance on unseen marketing scenarios.
- Deploying the application for wider access.

## 12. Project Summary

MarketMate AI demonstrates how an open-source language model can be adapted for a specialised marketing task using parameter-efficient fine-tuning.

The project combines Qwen2.5-0.5B, LoRA, Transformers, PEFT, PyTorch and Gradio to create an interactive AI marketing assistant.

**Project Status:** Prototype  
**Documentation:** Model Card  
**Training Method:** LoRA Fine-Tuning
