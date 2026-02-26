from google.oauth2 import service_account
from googleapiclient.discovery import build

SERVICE_FILE = "service_account.json"
SCOPES = ["https://www.googleapis.com/auth/spreadsheets"]


def get_sheet():
    creds = service_account.Credentials.from_service_account_file(
        SERVICE_FILE, scopes=SCOPES
    )
    service = build("sheets", "v4", credentials=creds)
    return service.spreadsheets()


# ======================
# WRITE / UPDATE CELL
# ======================
def write_cell(spreadsheet_id, cell, value):
    sheet = get_sheet()
    body = {"values": [[value]]}

    sheet.values().update(
        spreadsheetId=spreadsheet_id,
        range=cell,
        valueInputOption="RAW",
        body=body,
    ).execute()


# ======================
# DELETE ROW
# ======================
def delete_row(spreadsheet_id, row_index):
    sheet = get_sheet()

    body = {
        "requests": [{
            "deleteDimension": {
                "range": {
                    "sheetId": 0,
                    "dimension": "ROWS",
                    "startIndex": row_index - 1,
                    "endIndex": row_index,
                }
            }
        }]
    }

    sheet.batchUpdate(
        spreadsheetId=spreadsheet_id,
        body=body
    ).execute()


# ======================
# READ SHEET
# ======================
def read_sheet(spreadsheet_id, range_name="Sheet1"):
    sheet = get_sheet()
    result = sheet.values().get(
        spreadsheetId=spreadsheet_id,
        range=range_name
    ).execute()
    return result.get("values", [])