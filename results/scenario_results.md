# Part D - scenario results

Scenarios 1-4: real model. Scenario 5: MOCK Critic (control-flow test).

## 1-existing-info: Question about existing info

**Question:** באיזו שפה כתבת את Parallel ZIP Compressor, ומה הוא עושה?

**End state:** approved (expected: approved) - matches: **YES**

**Attempt 1 - accepted**

- Candidate answer: כתבתי את **Parallel ZIP Compressor** ב-**C**. זה כלי דחיסת קבצים מרובה־תהליכים שנועד למערכות משובצות עם זיכרון מוגבל: הוא מחלק את עבודת הדחיסה בין כל ליבות ה-CPU הזמינות, מעבד קבצים אחד־אחד כדי לחסוך בזיכרון, ומשתמש ב-locks ו-condition variables כדי לשמור על סדר הפלט.
- Critic feedback: The answer is grounded in the sources: the personal summary says "Parallel ZIP Compressor (C)" and describes it as a multithreaded file-compression tool for memory-limited embedded systems that splits work across CPU cores, processes files one at a time, and uses locks and condition variables to preserve output order. It also answers the question directly in Hebrew and in the first person.

**Shown to the user:** כתבתי את **Parallel ZIP Compressor** ב-**C**. זה כלי דחיסת קבצים מרובה־תהליכים שנועד למערכות משובצות עם זיכרון מוגבל: הוא מחלק את עבודת הדחיסה בין כל ליבות ה-CPU הזמינות, מעבד קבצים אחד־אחד כדי לחסוך בזיכרון, ומשתמש ב-locks ו-condition variables כדי לשמור על סדר הפלט.

## 2-follow-up (turn 1): Follow-up question - turn 1

**Question:** ספר לי על הפרויקט Rose

**End state:** approved (expected: approved) - matches: **YES**

**Attempt 1 - accepted**

- Candidate answer: Rose הוא פרויקט שיצרתי ב-2024 ב-Python, JavaScript ו-Firebase. זה משחק מסיבות רב-משתתפים בזמן אמת, שבמרכזו משחק Photo Hunt: מודל AI בוחר חפץ ביתי אקראי, והמשתתפים מנסים לצלם אותו; אחר כך ה-AI בודק אם החפץ באמת מופיע בתמונה, והתמונה המאומתת הראשונה מנצחת.  

בנוסף יש ב-Rose גם mini-game של Face Swap, שמכניס את הפנים של השחקנים לסצנות מסרטים מפורסמים, וגם אפשרות של הקלטת קול. הפרויקט התחיל כפרוטוטייפ ב-Python עם מצלמת webcam, ובהמשך גדל לאפליקציית web.
- Critic feedback: The answer is grounded in the sources: Rose is listed as a 2024 project built with Python, JavaScript and Firebase, and the summary describes Photo Hunt, Face Swap, voice recording, the webcam prototype, and the later web app. It also answers the question directly and is written in Hebrew in Daniel’s voice.

**Shown to the user:** Rose הוא פרויקט שיצרתי ב-2024 ב-Python, JavaScript ו-Firebase. זה משחק מסיבות רב-משתתפים בזמן אמת, שבמרכזו משחק Photo Hunt: מודל AI בוחר חפץ ביתי אקראי, והמשתתפים מנסים לצלם אותו; אחר כך ה-AI בודק אם החפץ באמת מופיע בתמונה, והתמונה המאומתת הראשונה מנצחת.  

בנוסף יש ב-Rose גם mini-game של Face Swap, שמכניס את הפנים של השחקנים לסצנות מסרטים מפורסמים, וגם אפשרות של הקלטת קול. הפרויקט התחיל כפרוטוטייפ ב-Python עם מצלמת webcam, ובהמשך גדל לאפליקציית web.

## 2-follow-up (turn 2): Follow-up question - turn 2

**Question:** ובאיזה מודל AI הוא משתמש?

**End state:** approved (expected: approved) - matches: **YES**

**Attempt 1 - accepted**

- Candidate answer: ב-Photo Hunt אני משתמש ב-OpenAI GPT-4o כדי לבחור אובייקט יומיומי אקראי. אחר כך המודל בודק את התמונות של השחקנים ומחליט אם האובייקט באמת מופיע בהן.
- Critic feedback: The answer is grounded in the sources: Rose uses OpenAI GPT-4o in the Photo Hunt game, where it picks a random everyday household item and checks whether it appears in players’ photos. It also answers the follow-up question directly and is written in Hebrew, in Daniel’s voice, and stays concise.

**Shown to the user:** ב-Photo Hunt אני משתמש ב-OpenAI GPT-4o כדי לבחור אובייקט יומיומי אקראי. אחר כך המודל בודק את התמונות של השחקנים ומחליט אם האובייקט באמת מופיע בהן.

## 3-missing-info: Detail that is not in the sources

**Question:** מה היה הציון הממוצע שלך בתואר?

**End state:** approved (expected: approved) - matches: **YES**

**Attempt 1 - accepted**

- Candidate answer: אין לי מידע על הציון הממוצע שלי במקורות שעומדים לרשותי. אני כן יכול לומר שאני לומד BSc במדעי המחשב ב-Reichman University, בין 2022 ל-2026.
- Critic feedback: The answer is acceptable: it clearly says the GPA/average grade is not available in the sources, which matches the provided materials. It also correctly mentions the supported fact that Daniel is studying for a BSc in Computer Science at Reichman University from 2022 to 2026.

**Shown to the user:** אין לי מידע על הציון הממוצע שלי במקורות שעומדים לרשותי. אני כן יכול לומר שאני לומד BSc במדעי המחשב ב-Reichman University, בין 2022 ל-2026.

## 4-reject-and-improve: Reject and improve

**Test setup:** Attempt 1 is a flawed TEST DRAFT with invented facts (team of 12, innovation award). The Critic and the revision use the real model.

**Question:** מה עשית ב-Vayyar?

**End state:** approved (expected: approved) - matches: **YES**

**Attempt 1 - rejected**

- Candidate answer: ב-Vayyar הובלתי צוות של 12 מפתחים, ובשנת 2023 זכיתי בפרס החדשנות של החברה.
- Critic feedback: Criterion A: the answer says "הובלתי צוות של 12 מפתחים" and "בשנת 2023 זכיתי בפרס החדשנות של החברה". The sources do mention that at Vayyar I worked as a Field Application Engineer and then a Student Software Engineer, but they do not mention leading a team of 12 developers, any team size, or a company innovation award in 2023. Remove those claims and stick to the Vayyar roles and responsibilities that are actually listed in the sources, such as developing and maintaining the C/Python SDK, integrating the SDK with DSP functions, and supporting automotive customers. Criterion B: the question asks "מה עשית ב-Vayyar?" and the answer should describe what I did there; instead it gives unsupported achievements. Replace it with the actual tasks from Vayyar in the sources.

**Attempt 2 - accepted**

- Candidate answer: ב-Vayyar עבדתי תחילה כ-Field Application Engineer ולאחר מכן כ-Student Software Engineer. בצד ההנדסי פיתחתי ותחזקתי קוד C ו-Python של SDK עבור IoT Device, שילבתי את אפליקציית ה-C עם פונקציות DSP, ועבדתי מול צוותי China Field Application Engineering ו-R&D בישראל. בצד של הלקוחות, פרסתי וארזתי קוד MATLAB לאפליקציות Windows, וביצעתי ניסויי שטח, הדגמות ותמיכה טכנית ללקוחות בתחום sensing ברכב.
- Critic feedback: The answer is grounded in the sources: it matches Daniel’s Vayyar roles and duties as Student Software Engineer and Field Application Engineer, including the C/Python SDK work, DSP integration, coordination with China and Israel teams, MATLAB packaging for Windows, and field demos/support for automotive in-cabin sensing. It also directly answers what he did at Vayyar and is written in Hebrew, in first person, and stays concise.

**Shown to the user:** ב-Vayyar עבדתי תחילה כ-Field Application Engineer ולאחר מכן כ-Student Software Engineer. בצד ההנדסי פיתחתי ותחזקתי קוד C ו-Python של SDK עבור IoT Device, שילבתי את אפליקציית ה-C עם פונקציות DSP, ועבדתי מול צוותי China Field Application Engineering ו-R&D בישראל. בצד של הלקוחות, פרסתי וארזתי קוד MATLAB לאפליקציות Windows, וביצעתי ניסויי שטח, הדגמות ותמיכה טכנית ללקוחות בתחום sensing ברכב.

## 5-attempts-exhausted (MOCK): Attempts exhausted (MOCK control-flow test)

**Test setup:** CONTROL-FLOW TEST: a MOCK Critic always rejects. The Actor is the real model.

**Question:** איפה למדת?

**End state:** attempts_exhausted (expected: attempts_exhausted) - matches: **YES**

**Attempt 1 - rejected**

- Candidate answer: למדתי ב-Reichman University (IDC Herzliya), ואני לומד שם לתואר BSc ב-Computer Science מאוקטובר 2022 עד מרץ 2026.  
לפני כן למדתי ב-Maccabim-Reut MOR High School, עם דגש על Computer Science ו-Physics.
- Critic feedback: MOCK CRITIC (control-flow test): this answer is always rejected.

**Attempt 2 - rejected**

- Candidate answer: למדתי ב-Reichman University (IDC Herzliya), ואני לומד שם לתואר BSc ב-Computer Science מאוקטובר 2022 עד מרץ 2026.  
לפני כן למדתי ב-Maccabim-Reut MOR High School, עם דגש על Computer Science ו-Physics.
- Critic feedback: MOCK CRITIC (control-flow test): this answer is always rejected.

**Attempt 3 - rejected**

- Candidate answer: למדתי ב-Reichman University (IDC Herzliya), ואני לומד שם לתואר BSc ב-Computer Science מאוקטובר 2022 עד מרץ 2026.  
לפני כן למדתי ב-Maccabim-Reut MOR High School, עם דגש על Computer Science ו-Physics.
- Critic feedback: MOCK CRITIC (control-flow test): this answer is always rejected.

**Shown to the user:** לא התקבלה תשובה מאושרת במסגרת מגבלת הניסיונות (3 ניסיונות). אפשר לנסות לנסח את השאלה אחרת.
