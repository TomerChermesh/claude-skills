<p align="center">
  <img src="../../assets/mail-polish-card.svg" alt="Mail Polish: turns a messy mailbox into a clean one" width="760">
</p>

<p align="center">
  <a href="../../README.md#install"><img src="../../assets/btn-install.svg" alt="Install via marketplace" height="44"></a>
  &nbsp;
  <a href="https://github.com/TomerChermesh/claude-skills/releases/latest/download/mail-polish.zip"><img src="../../assets/btn-download.svg" alt="Download ZIP" height="44"></a>
</p>

<p align="center"><b>English</b> · <a href="#עברית">עברית</a></p>

Turn a messy mailbox into a clean one: real mail rescued from spam, an inbox that holds only what needs you, a tidy folder tree, and filters that keep it that way.

Install ID: `mail-polish@tomer-skills`

## Before / after

<p align="center">
  <img src="../../assets/mail-polish-before-after.svg" alt="Before: 2,417 inbox messages, real mail in spam, vague folders. After: 6 inbox messages, a clean folder tree, junk in trash, filters ready." width="100%">
</p>

---

## English

### What it does

| Step | What happens |
| :- | :- |
| **1. Spam rescue** | Finds legitimate mail in spam (banks, government, people you write to, real receipts) and moves it back after you confirm. |
| **2. Inbox triage** | Classifies every thread: needs action (stays), file to a folder, junk, or unsure (stays). |
| **3. Folder tree** | Builds a clean tree from what your mailbox actually contains. Mail lives only in leaf folders, no empty folders, no "Misc" or "Other". |
| **4. Folder audit** | Finds misfiled mail, duplicate folders ("Payrolls" vs "Payslips") and junk that crept in. |
| **5. Filters** | Writes a filter for every recurring sender. For Gmail you get an importable `mailFilters.xml`; for Outlook, a rules table with steps. |

A full run does all five steps. If a full run happened in the last ~30 days, it does a quick run (spam, inbox and filters only).

### Safety

- **Nothing is deleted without your yes.** You see what will be trashed, grouped by sender with counts, before anything moves.
- **Trash only, never permanent delete.** Everything is recoverable for about 30 days.
- **Important mail is kept:** receipts, invoices, contracts, tax, medical, government, payslips, tickets and personal mail.
- **Uncertain items stay in the inbox** and are listed as open questions instead of being guessed.
- Filters never auto-archive mail that may need action (tax authority, government, bank alerts).

### Requirements

Access to your mailbox: a Gmail or Outlook connector in Claude, or your webmail open in a browser Claude can use.

### Usage

Ask Claude something like *"clean up my inbox"* or *"organize my Gmail"*.

---

<div dir="rtl">

## עברית

### מה הסקיל עושה

| שלב | מה קורה |
| :- | :- |
| **1. הצלה מספאם** | מוצא בספאם מיילים אמיתיים (בנקים, גופים ממשלתיים, אנשים שהתכתבת איתם, קבלות אמיתיות) ומחזיר אותם אחרי אישור שלך. |
| **2. מיון האינבוקס** | מסווג כל שרשור: צריך טיפול (נשאר), לתיוק בתיקייה, זבל, או לא בטוח (נשאר). |
| **3. מבנה תיקיות** | בונה עץ תיקיות מסודר לפי מה שיש בפועל בתיבה שלך. מיילים נמצאים רק בתיקיות הקצה, אין תיקיות ריקות ואין "שונות" או "כללי". |
| **4. ביקורת תיקיות** | מוצא מיילים שתויקו במקום הלא נכון, תיקיות כפולות ("Payrolls" מול "Payslips") וזבל שהצטבר. |
| **5. פילטרים** | כותב פילטר לכל שולח שחוזר על עצמו. ב-Gmail מקבלים קובץ `mailFilters.xml` שאפשר לייבא; ב-Outlook מקבלים טבלת כללים עם הוראות. |

ריצה מלאה עוברת על כל חמשת השלבים. אם הייתה ריצה מלאה ב-30 הימים האחרונים בערך, מתבצעת ריצה מהירה (ספאם, אינבוקס ופילטרים בלבד).

### בטיחות

- **שום דבר לא נמחק בלי אישור שלך.** לפני שמשהו זז, מוצג לך מה יעבור לפח, מקובץ לפי שולח ועם כמויות.
- **רק לפח, אף פעם לא מחיקה לצמיתות.** אפשר לשחזר הכל במשך כ-30 יום.
- **מיילים חשובים נשמרים:** קבלות, חשבוניות, חוזים, מס, רפואה, גופים ממשלתיים, תלושי שכר, כרטיסים ומיילים אישיים.
- **מיילים שאין ודאות לגביהם נשארים באינבוקס** ומופיעים ברשימת שאלות פתוחות במקום ניחוש.
- הפילטרים אף פעם לא מעבירים לארכיון באופן אוטומטי מיילים שעשויים לדרוש טיפול (רשות המסים, גופים ממשלתיים, התראות מהבנק).

### דרישות

גישה לתיבת המייל: חיבור (connector) של Gmail או Outlook ב-Claude, או תיבת הדואר פתוחה בדפדפן ש-Claude יכול להשתמש בו.

### שימוש

מבקשים מ-Claude משהו כמו *"תסדר לי את תיבת המייל"* או *"תארגן לי את ה-Gmail"*.

</div>
