"""
APTIVO — Excel Exporter
Converts MCQ JSON array to a formatted .xlsx file.
"""
import pandas as pd
import os
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

COLUMNS = [
    "subject", "topic", "subtopic", "question",
    "optionA", "optionB", "optionC", "optionD",
    "correct_option", "explanation", "difficulty"
]

COLUMN_HEADERS = [
    "Subject", "Topic", "Subtopic", "Question",
    "Option A", "Option B", "Option C", "Option D",
    "Correct Option", "Explanation", "Difficulty"
]

DIFFICULTY_COLORS = {
    "Easy": "C6EFCE",
    "Medium": "FFEB9C",
    "Hard": "FFC7CE",
}

def export_to_excel(mcqs: list, output_path: str = "APTIVO_MCQs.xlsx") -> str:
    """Export MCQ list to a styled Excel file."""
    df = pd.DataFrame(mcqs)

    # Ensure all columns exist
    for col in COLUMNS:
        if col not in df.columns:
            df[col] = ""

    df = df.reindex(columns=COLUMNS)
    df.columns = COLUMN_HEADERS

    with pd.ExcelWriter(output_path, engine="openpyxl") as writer:
        df.to_excel(writer, index=False, sheet_name="MCQs")
        wb = writer.book
        ws = writer.sheets["MCQs"]

        # ── Header styling ──────────────────────────────────────────────────────
        header_fill = PatternFill("solid", fgColor="1E3A5F")
        header_font = Font(bold=True, color="FFFFFF", size=11)
        header_align = Alignment(horizontal="center", vertical="center", wrap_text=True)

        for cell in ws[1]:
            cell.fill = header_fill
            cell.font = header_font
            cell.alignment = header_align

        ws.row_dimensions[1].height = 30

        # ── Column widths ───────────────────────────────────────────────────────
        col_widths = {1:14, 2:22, 3:20, 4:60, 5:30, 6:30, 7:30, 8:30, 9:14, 10:50, 11:12}
        for col_idx, width in col_widths.items():
            ws.column_dimensions[get_column_letter(col_idx)].width = width

        # ── Row styling ─────────────────────────────────────────────────────────
        thin_border = Border(
            left=Side(style='thin'), right=Side(style='thin'),
            top=Side(style='thin'), bottom=Side(style='thin')
        )

        for row_idx, row in enumerate(ws.iter_rows(min_row=2, max_row=ws.max_row), start=2):
            diff_cell = row[10]  # Difficulty column (index 10)
            diff_val = str(diff_cell.value or "")
            row_fill = PatternFill("solid", fgColor=DIFFICULTY_COLORS.get(diff_val, "FFFFFF"))
            alt_fill = PatternFill("solid", fgColor="F5F5F5") if row_idx % 2 == 0 else PatternFill("solid", fgColor="FFFFFF")

            for cell in row:
                cell.border = thin_border
                cell.alignment = Alignment(horizontal="left", vertical="top", wrap_text=True)
                # Color difficulty cell
                if cell.column == 11:
                    cell.fill = row_fill
                    cell.alignment = Alignment(horizontal="center", vertical="center")
                else:
                    cell.fill = alt_fill

            ws.row_dimensions[row_idx].height = 60

        # ── Freeze header row ───────────────────────────────────────────────────
        ws.freeze_panes = "A2"

        # ── Add summary sheet ───────────────────────────────────────────────────
        ws_summary = wb.create_sheet("Summary")
        ws_summary["A1"] = "APTIVO MCQ Extraction Summary"
        ws_summary["A1"].font = Font(bold=True, size=14, color="1E3A5F")
        ws_summary["A3"] = "Total MCQs"
        ws_summary["B3"] = len(df)
        ws_summary["A4"] = "Easy"
        ws_summary["B4"] = (df["Difficulty"] == "Easy").sum()
        ws_summary["A5"] = "Medium"
        ws_summary["B5"] = (df["Difficulty"] == "Medium").sum()
        ws_summary["A6"] = "Hard"
        ws_summary["B6"] = (df["Difficulty"] == "Hard").sum()
        ws_summary["A8"] = "By Subject"
        ws_summary["A8"].font = Font(bold=True)
        row = 9
        for subject, count in df["Subject"].value_counts().items():
            ws_summary.cell(row=row, column=1, value=subject)
            ws_summary.cell(row=row, column=2, value=count)
            row += 1

        ws_summary.column_dimensions["A"].width = 25
        ws_summary.column_dimensions["B"].width = 12

    return output_path
