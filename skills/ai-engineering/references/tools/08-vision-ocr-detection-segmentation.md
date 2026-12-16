# Vision: OCR / document parsing, detection, segmentation

> From model-landscape.md §8. [V] = provider docs; [U] = secondary.

## Trigger
Pixels in, structured meaning out: reading documents, finding/segmenting objects in images or video, zero-shot image classification.

## Pick by scenario

### Willing to pay: hosted doc-vision / VLM APIs
- Mistral OCR (`mistral-ocr-latest`, `POST https://api.mistral.ai/v1/ocr`) [V docs.mistral.ai]; Google Gemini vision via AI Studio (free tier available, key at https://aistudio.google.com/app/apikey) [V ai.google.dev]; Azure Document Intelligence / Form Recognizer [U].
- Minimal request [V docs.mistral.ai]:
```bash
curl https://api.mistral.ai/v1/ocr \
  -H "Authorization: Bearer $MISTRAL_API_KEY" -H "Content-Type: application/json" \
  -d '{"model": "mistral-ocr-latest", "document": {"type": "document_url", "document_url": "https://example.com/scan.pdf"}}'
```

### Free / local / private: dedicated open OCR + SAM 3
- OCR/doc parsing (2026 open SOTA): **PaddleOCR-VL (0.9B–1.6B)**, **MinerU2.5-Pro 1.2B**, **GLM-OCR**, **dots.ocr (MIT)**, TeleOCR/OvisOCR2 [U]; **Granite-Docling-258M** for page→structure without an OCR pipeline [V HF ibm-granite/granite-docling-258M]. All ≤~3B → CPU-ok at slow speed, fast on any GPU.
- Setup: `pip install paddleocr` / `pip install docling` / models from HF; e.g. `paddleocr --input img.png --output out/` [V github.com/PaddlePaddle/PaddleOCR].
- Detection/segmentation: **YOLO26** (one model: detect/segment/pose/OBB) [U docs.ultralytics.com]; **RF-DETR** real-time [U]; **SAM 3 / 3.1** (Meta, text-promptable concept segmentation + tracking, 2026) [V docs.ultralytics.com/models/sam-3, ai.meta.com/blog/segment-anything-model-3]; SAM weights gated under SAM License [V/U].
- Zero-shot image classification: **SigLIP 2** (ViT-SO400M) [U].
- Hardware: 1–3B vision models run on CPU (seconds/image) or any 4–8 GB GPU.

### Free hosted tier
- NVIDIA build.nvidia.com free trial endpoints for vision NIMs [V]; HF serverless inference for small vision models [V huggingface.co/pricing]; Google AI Studio free tier for Gemini vision [V].

## Edge uses
- Planogram compliance / shelf monitoring on retail edge cameras (YOLO26): https://www.ultralytics.com/blog/using-ultralytics-yolo26-for-planogram-compliance-detection [V]
- On-device receipt-scanning apps (no cloud round-trip): https://github.com/emanuelegaliano/Receipt [U]; https://github.com/bhimrazy/receipt-ocr [U]
- Insurance-claims / KYC form automation with PaddleOCR-VL / MinerU: https://invoicedataextraction.com/blog/open-source-ocr-invoice-extraction [U]; https://automationedge.com/blogs/insurance-document-automation/ [U]
- Concept-based video search ("segment every delivery truck in 48 h of footage", SAM 3 tracking): https://ai.meta.com/blog/segment-anything-model-3/ [V]; https://pyimagesearch.com/2026/03/02/sam-3-for-video-concept-aware-segmentation-and-object-tracking/ [U]
- Medical imaging triage worklists (torchxrayvision, 14 pathologies): https://github.com/mlmed/torchxrayvision [U]
- Industrial defect isolation on assembly lines where fixed-class detectors break: https://www.technolynx.com/post/sam-segment-anything-model-on-an-inspection-line-what-it-does-and-where/ [U]

## When NOT to use
Simple clean machine-printed text → Tesseract/PaddleOCR-lite is enough; "segment anything named in words" → that is exactly SAM 3 [V]; handwriting-heavy degraded scans may still need dedicated OCR [U].
