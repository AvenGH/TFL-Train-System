#SQL Functions for adding, displaying, modifying and deleting flights

from database import connection, cursor

def get_records():
    cursor.execute("SELECT * FROM scanned_in")
    return cursor.fetchall()

def select_record(oysterID):
    cursor.execute("SELECT * FROM scanned_in WHERE id = %s", (oysterID,))
    return cursor.fetchone()

def scan_in(oysterID, station1, zone1):
    cursor.execute(
        "INSERT INTO scanned_in (id, \"departureStation\", \"departureZone\") VALUES (%s, %s, %s)",
        (oysterID, station1, zone1)
    )

def scan_out(oysterID):
    cursor.execute("DELETE FROM scanned_in WHERE id = %s", (oysterID,))

def update_oyster_id(oysterID, field, value):
    query = f"UPDATE scanned_in SET {field} = %s WHERE id = %s"
    cursor.execute(query, (value, oysterID))

def clear_table():
    cursor.execute(f"DELETE FROM scanned_in")

def update(record):
    updated_record = select_record(record['id'])
    if updated_record:
        record.update(updated_record)


# TESTING AREA:
#--------------------------------------------

#type a command...

