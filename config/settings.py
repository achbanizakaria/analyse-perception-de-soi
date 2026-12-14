"""Paths and parameters specified by the questionnaire and the assignment."""

from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
RAW_WORKBOOK = PROJECT_ROOT / "data" / "raw" / "DataSet1.xlsx"
SUBJECT_DOCUMENT = PROJECT_ROOT / "docs" / "subject.docx"
PROCESSED_DIR = PROJECT_ROOT / "data" / "processed"
RESULTS_DIR = PROJECT_ROOT / "results"

RESPONSE_SHEET = "Donnees_Originales"
DICTIONARY_SHEET = "tout"
ID_COLUMN = "N"
DEMOGRAPHIC_COLUMNS = ("SEX", "Tr_Age", "Stsoc", "Cat_Nsco", "Cat_fct")
ITEM_COLUMNS = (
    "JCS", "JAL", "JSU", "JSA", "JMC", "JSM", "NSN", "NSG", "JAM",
    "VCP", "JDS", "JMS", "JBS", "JAP", "ASI", "SCB", "JDP",
)

LIKERT_MIN = 1
LIKERT_MAX = 5
LOADING_THRESHOLD = 0.40
KMO_REVIEW_THRESHOLD = 0.50
TARGET_CUMULATIVE_VARIANCE = (0.65, 0.75)
SIGNIFICANCE_LEVEL = 0.05
SCORE_DECIMALS = 2
LOW_SCORE_MAX = 2.33
MEDIUM_SCORE_MAX = 3.67
