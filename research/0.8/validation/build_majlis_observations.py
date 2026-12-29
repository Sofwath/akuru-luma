#!/usr/bin/env python3
"""Rebuild eight bounded evidence crops from the exact reviewed Majlis rasters.

This script performs no transcription, contact classification, or fetching.
Interpretations below are the independently recorded visual review. Cropping
and nearest-neighbor enlargement do not add detail to the source pixels.
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path

from PIL import Image


HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
INPUT = REPO / "build/manuscript-study"
OUTPUT = HERE / "majlis-crops"

PAGES = {
    "majlis-1932-p1.jpg": {
        "size": [1224, 1584],
        "sha256": "d854538cc28beb386a67843d921889cbc44b0cd247aa8f4f4d5f566ff4441ac0",
        "source_group": "majlis-504",
        "pdf_page": 1,
    },
    "majlis-1932-p3.jpg": {
        "size": [791, 1024],
        "sha256": "30f42c8bd90b648069a3ce348a7d8c31fee08c3a242f29fe891103fbd2e803a9",
        "source_group": "majlis-504",
        "pdf_page": 3,
    },
    "majlis-1932-p6.jpg": {
        "size": [1224, 1584],
        "sha256": "7fefa9494ecf351f73a2a488e8afd1e595be23eb28601cbf320340100bd05bf4",
        "source_group": "majlis-504",
        "pdf_page": 6,
    },
    "majlis-1942-p4.jpg": {
        "size": [1086, 1536],
        "sha256": "c7e0a9d927e3b429294ee21c47bce983ca3cf685d32e5c82f9e151227992ee81",
        "source_group": "majlis-742",
        "pdf_page": 4,
        "visible_page_number": 3,
    },
    "majlis-1942-p6.jpg": {
        "size": [1086, 1536],
        "sha256": "3ad390af5522c65c400be85d47962f447c04bf142bd35bd8d878fdfa64587c5c",
        "source_group": "majlis-742",
        "pdf_page": 6,
        "visible_page_number": 5,
    },
    "majlis-1942-p9.jpg": {
        "size": [1086, 1536],
        "sha256": "8e11b082647f07ba544d16d87b7a72a13859dd24c2dc528c14f75229ce82d0f8",
        "source_group": "majlis-742",
        "pdf_page": 9,
        "visible_page_number": 8,
    },
    "majlis-1942-p13.jpg": {
        "size": [1191, 1684],
        "sha256": "d75058552b0e6371e8a33adf6232c4877d88135f5914ea3745e2e7c58d76dafa",
        "source_group": "majlis-742",
        "pdf_page": 13,
        "visible_page_number": 12,
    },
}

OBSERVATIONS = [
    {
        "id": "M32-01",
        "input": "majlis-1932-p1.jpg",
        "crop": [235, 268, 1018, 410],
        "scale": 2,
        "file": "1932-p1-mixed-opening.png",
        "scripts": ["Thaana", "Arabic"],
        "classification": ["mixed-script-control", "ruling-exclusion"],
        "observation": "Connected Arabic spans coexist with small Thaana runs. A blue paper rule passes through the lower Thaana body row.",
    },
    {
        "id": "M32-02",
        "input": "majlis-1932-p3.jpg",
        "crop": [140, 398, 640, 448],
        "scale": 2,
        "file": "1932-p3-body-and-rule.png",
        "scripts": ["Thaana", "Arabic"],
        "classification": ["spacing-observation", "ruling-exclusion", "resolution-limit"],
        "observation": "Small writing rows retain distinct bodies and upper marks. Native raster resolution and ruling limit any contact claim.",
    },
    {
        "id": "M32-03",
        "input": "majlis-1932-p6.jpg",
        "crop": [800, 280, 990, 325],
        "scale": 4,
        "file": "1932-p6-tail-endpoints.png",
        "scripts": ["Thaana"],
        "classification": ["detached-tail", "ruling-exclusion"],
        "observation": "An extended horizontal body remains visibly separate from the curved neighbor; the paper rule continues across and beyond the dark endpoints.",
    },
    {
        "id": "M32-04",
        "input": "majlis-1932-p6.jpg",
        "crop": [210, 580, 565, 636],
        "scale": 3,
        "file": "1932-p6-low-tail-detail.png",
        "scripts": ["Thaana"],
        "classification": ["detached-tail", "unresolved-near-touch", "ruling-exclusion"],
        "observation": "The long central horizontal form has distinct neighbors and upper marks. A compact cluster remains unresolved because blurred few-pixel strokes cross the rule.",
        "candidate": {
            "crop_in_input_coordinates": [247, 598, 274, 623],
            "state": "unresolved-near-touch",
            "unicode_pair": None,
            "word_transcription": None,
            "threshold_test_performed": False,
            "accepted_as_body_contact": False,
            "reason": "Component boundary, base identities and intentional connection are not established.",
        },
    },
    {
        "id": "M42-01",
        "input": "majlis-1942-p4.jpg",
        "crop": [290, 1080, 1000, 1165],
        "scale": 2,
        "file": "1942-p4-thaana-tail.png",
        "scripts": ["Thaana"],
        "classification": ["detached-tail", "body-form-variation"],
        "observation": "A conspicuous long horizontal body sits among visibly separated Thaana shapes, with varied head and loop forms.",
    },
    {
        "id": "M42-02",
        "input": "majlis-1942-p6.jpg",
        "crop": [180, 580, 890, 655],
        "scale": 2,
        "file": "1942-p6-detached-row.png",
        "scripts": ["Thaana"],
        "classification": ["detached-tail", "spacing-observation", "body-form-variation"],
        "observation": "Distinct bodies, sloping descenders and separate fili coexist with variable proximity and an extended horizontal form.",
    },
    {
        "id": "M42-03",
        "input": "majlis-1942-p9.jpg",
        "crop": [55, 260, 820, 353],
        "scale": 2,
        "file": "1942-p9-mixed-script.png",
        "scripts": ["Thaana", "Arabic"],
        "classification": ["mixed-script-control", "detached-tail"],
        "observation": "A connected Arabic title at the right is adjacent to separated Thaana bodies at the left, including a long horizontal form.",
    },
    {
        "id": "M42-04",
        "input": "majlis-1942-p13.jpg",
        "crop": [95, 620, 720, 720],
        "scale": 2,
        "file": "1942-p13-script-boundary.png",
        "scripts": ["Thaana", "Arabic"],
        "classification": ["mixed-script-control"],
        "observation": "The short Thaana run at the left is separate from the connected Arabic title at the right. Most conspicuous long curves elsewhere on the page belong to Arabic script.",
    },
]


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> None:
    # Validate every required input before writing any derivative.
    for name, record in PAGES.items():
        path = INPUT / name
        if not path.is_file():
            raise SystemExit(f"Required reviewed raster is missing: {path}")
        if sha256(path) != record["sha256"]:
            raise SystemExit(f"Input hash changed; review coordinates before rebuilding: {name}")
        with Image.open(path) as im:
            if list(im.size) != record["size"]:
                raise SystemExit(f"Input dimensions changed: {name}")

    OUTPUT.mkdir(exist_ok=True)
    observations = []
    for observation in OBSERVATIONS:
        record = dict(observation)
        with Image.open(INPUT / record["input"]) as im:
            left, top, right, bottom = record["crop"]
            if not (0 <= left < right <= im.width and 0 <= top < bottom <= im.height):
                raise SystemExit(f"Invalid crop bounds: {record['id']}")
            crop = im.crop((left, top, right, bottom))
            record["native_crop_dimensions"] = list(crop.size)
            scale = record["scale"]
            output_image = crop.resize(
                (crop.width * scale, crop.height * scale),
                Image.Resampling.NEAREST,
            )
            target = OUTPUT / record["file"]
            output_image.save(target)
            record["output_dimensions"] = list(output_image.size)
            record["output_sha256"] = sha256(target)
            record["output_path"] = str(target.relative_to(HERE))
            record["input_sha256"] = PAGES[record["input"]]["sha256"]
            record["evidence_state"] = "visual-observation"
            record["word_transcription"] = None
            record["authenticated_join_pair"] = None
            observations.append(record)

    register = {
        "schema": "akuru-luma.majlis-observations.v1",
        "review_date": "2026-12-29",
        "review_scope": "Seven supplied page rasters viewed in full, with eight bounded crops independently examined. No complete-document word census or diplomatic transcription.",
        "coordinate_convention": "[left, top, right, bottom], right and bottom excluded; pixels in the exact named supplied page raster, not original manuscript/PDF coordinates.",
        "processing": "Crop and integer nearest-neighbor enlargement only; no sharpening, cleanup, thresholding, tracing or generated reconstruction.",
        "independent_hand_count": None,
        "authenticated_new_join_pair_count": 0,
        "sources": [
            {
                "id": "majlis-504",
                "catalogue_url": "https://archive.majlis.gov.mv/handle/123456789/504",
                "pdf_url": "https://archive.majlis.gov.mv/bitstream/123456789/504/3/rb_1_%20shamshudheenIII_27-12-1932.pdf-2.pdf",
                "catalogue_date": "1932-12-22",
                "filename_date": "1932-12-27",
                "date_conflict": "Unresolved day discrepancy. Catalogue date is not silently replaced by the filename date.",
                "physical_copy_date": None,
                "scribe": None,
                "catalogued_submitting_party": "Sultan Muhammad Shamsudheen III; not treated as a scribe attribution.",
                "reviewed_pdf_pages": [1, 3, 6],
            },
            {
                "id": "majlis-742",
                "catalogue_url": "https://archive.majlis.gov.mv/handle/123456789/742",
                "pdf_url": "https://archive.majlis.gov.mv/bitstream/123456789/742/1/constitution_Qaanoonuasaasy1942_23-04-1942.pdf.pdf",
                "catalogue_date": "1942-04-23",
                "filename_date": "1942-04-23",
                "physical_copy_date": None,
                "scribe": None,
                "reviewed_pdf_pages": [4, 6, 9, 13],
            },
        ],
        "page_rasters": PAGES,
        "observations": observations,
        "limitations": [
            "Two source groups are not a verified count of independent hands.",
            "No exact Thaana word or base/fili sequence is newly authenticated here.",
            "Arabic connections, horizontal ruling and vertical borders are excluded from Thaana body-contact counts.",
            "Visible pixel continuity cannot establish pen timing or mandatory historical joining rules.",
            "Full PDFs and full page rasters are not redistributed by this supplement.",
        ],
    }
    (HERE / "majlis-observations.json").write_text(
        json.dumps(register, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print(f"Wrote {len(observations)} bounded crops and majlis-observations.json.")


if __name__ == "__main__":
    main()
