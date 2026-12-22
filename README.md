# Teacher Desk

Two classroom apps in one file. It works offline in a web browser, with nothing to install.

| App | What it does |
|---|---|
| **Classroom Kit** | Attendance, seating chart, name picker, groups, reporters, timer, team scores and lesson flow. Made for the projector. |
| **Class Record** | Scores, DepEd term and final grades, class summary and printable reports. Private to the teacher. |

## How to use it

Try it online: https://cedtekhub.github.io/Teacher-Desk/

For real grades, use the downloaded file:

1. Download `teacher-desk.html` and save it on your computer.
2. Double-click it to open it in your browser.
3. Add your class in the Classroom Kit, then open Class Record and import it.

After the first import, names and attendance update each time you open Class Record. Grades never go back to the Classroom Kit.

## Your data

Classes, attendance and grades are saved only in the browser you use. There is no password, so use it on a computer you trust. Save a backup from each app every week.

**Never upload backup files or grade downloads to this repository.** They contain student information.

## DepEd grading

Class Record uses the Adjusted Transmutation Table and subject weights from DepEd Order No. 015, s. 2026, for SY 2026–2027 only. The figures were taken from teacher websites, not the official document, so check them against your school's official copy before you use real grades. The table is shown in Class Record under **Setup**.

## Files

| File | Purpose |
|---|---|
| `teacher-desk.html` | The complete app. This is the only file you need. |
| `classroom-kit.html`, `class-record.html` | The two apps on their own, used to build the complete app. |
| `index.html` | Opens the app from the web link. |
| `build.py` | Combines them again after a change: `python build.py` |
