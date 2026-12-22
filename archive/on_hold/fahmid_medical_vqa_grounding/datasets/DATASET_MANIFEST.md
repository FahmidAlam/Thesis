# Fahmid (Topic B) — Downloaded Datasets Manifest

**Topic:** Spatial Grounding and Selective Abstention for Medical Visual Question Answering  
**Source Brief:** [THESIS_DATASETS_AND_FEASIBILITY_BRIEF.pdf](../../advisor_submission/THESIS_DATASETS_AND_FEASIBILITY_BRIEF.pdf)  
**Target Directory:** `f:\Thesis\active_thesis\topics\fahmid_medical_vqa_grounding\datasets\`  
**Remaining Free Space on `F:`:** `17.04 GB` (originally `18.69 GB` free prior to downloads)

---

## 1. Immediately Publicly Downloadable Datasets

| Dataset | Local Folder | Status | Verified Contents & Disk Usage | Source / License |
|---|---|---|---|---|
| **SLAKE** | [slake/](slake/) | **Complete & Verified** | `2,605` files (`462.85 MB`): `train.json` (`9,835` QA), `validation.json` (`2,099` QA), `test.json` (`2,094` QA) = `14,028` QA pairs across `642` image folders (`CT: 6,639`, `X-Ray: 4,214`, `MRI: 3,175` QAs; `0` missing image paths); `imgs.zip` & `KG.zip` verified & extracted; `mask.txt`, `README.md`. | [BoKelvin/SLAKE](https://huggingface.co/datasets/BoKelvin/SLAKE) (`CC BY 4.0` card) |
| **VQA-RAD** | [vqa_rad/](vqa_rad/) | **Complete & Verified** | `319` files (`19.84 MB`): `315/315` images in `images/`, `VQA_RAD Dataset Public.json` (`2,248` QA pairs across `HEAD: 715`, `CHEST: 794`, `ABD: 739`; `0` missing image paths), `.xlsx`, `.xml`, `Readme.docx`. | [OSF 89kps](https://osf.io/89kps/) (Academic/Research) |
| **ChestX-Det** | [chestx_det/](chestx_det/) | **Complete & Verified** | `3,623` files (`2,757.47 MB`): GitHub repo (`ChestX_Det_train.json` = `3,025` images, `ChestX_Det_test.json` = `553` images), `train_data.zip` & `test_data.zip` verified (`testzip=None`) and extracted into `train/` and `test/` (`0` missing images). | [Deepwise-AILab/ChestX-Det-Dataset](https://github.com/Deepwise-AILab/ChestX-Det-Dataset) (`Apache 2.0`) |
| **NIH ChestX-ray8 / 14** | [nih_chestxray14/](nih_chestxray14/) | **Metadata & BBox Complete; Raw Images Skipped (Storage Limit)** | `7` files (`11.37 MB`): `BBox_List_2017.csv` (`984` box rows across `880` unique images), `Data_Entry_2017_v2020.csv`, `train_val_list.txt`, `test_list.txt`, `README_CHESTXRAY.pdf`, `FAQ_CHESTXRAY.pdf`, and official `batch_download_zips.py`. The 12 raw image archives (`images_001.tar.gz`–`images_012.tar.gz`) total `41.98 GiB` on Box, exceeding `F:`'s capacity (`18.69 GB` free originally). | [NIH Box ChestXray-NIHCC](https://nihcc.app.box.com/v/ChestXray-NIHCC) (Public Research; attribution required) |

---

## 2. Credential-Gated Datasets (PhysioNet Verification + CITI Training + DUA Required)

| Dataset | Local Folder | Status | Verified Notes & Disk Usage | Access / Blocker |
|---|---|---|---|---|
| **GEMeX** | [gemex/](gemex/) | **Sample Annotations Only; Images Blocked** | `4` files (`0.07 MB`): `closed_ended_question.jsonl`, `multi_choice_question.jsonl`, `open_ended_question.jsonl`, `single_choice_question.jsonl` (`20` sample rows each, `80` rows total from `BoKelvin/GEMeX-VQA`). | Raw `MIMIC-CXR v2.1.0` images require PhysioNet credentialing, CITI training, and signed DUA. |
| **HEAL-MedVQA** | [heal_medvqa/](heal_medvqa/) | **Annotations + RLE Masks Downloaded; Embedded Images Not Downloaded** | `3` files (`136.04 MB`): `README.md`, `data/train-00000-of-00001.parquet` (`23,091` rows), `data/test-00000-of-00001.parquet` (`3,933` rows) containing `image_id`, `question_id`, `question`, `answer`, `anatomy`, `question_type`, `mask_rle`, `mask_h`, `mask_w`. | Source `MIMIC-CXR` and `VinDr-CXR` on PhysioNet require credentialed DUA. Note: `MM-Hallu/HEAL-MedVQA` root shards (`train-*.parquet`, `test-*.parquet`) embed the `19,231`-row `VinDr-CXR` PNG subset (`12.44 GiB` / `13.36 GB` download), which was skipped here to preserve `F:` disk headroom (`17.04 GB` free). |
| **MS-CXR** | — | **Blocked (Credential-Gated)** | Not downloaded. Confirmed `<Credentialed Access>` on PhysioNet (`MS_CXR_Local_Alignment_v1.1.0.{json,csv}`), mapped to `MIMIC-CXR`. | Requires PhysioNet credentialed user approval + signed `PhysioNet Credentialed Health Data License 1.5.0` DUA + `MIMIC-CXR` images. |

---

## 3. Open Raw Image Archives (No Built-In VQA or Grounding Masks)

- **MedPix (NLM/NIH)** (`https://medpix.nlm.nih.gov/home`) and **The Cancer Imaging Archive (TCIA)** (`https://www.cancerimagingarchive.net/`): Not downloaded. Per the feasibility brief, these are multi-terabyte raw web portals without built-in VQA pairs or grounding masks (useful only for custom clinician annotation).
