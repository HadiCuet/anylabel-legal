# AnyLabel — Privacy Policy

**Effective date:** December 25, 2026

AnyLabel is an app for iPhone and Mac for designing labels and printing them on a label printer you already own, over Bluetooth, over AirPrint or, on a Mac, on a printer set up there: shipping labels, pantry jars, price tags and more. This policy explains, in plain English, what the app keeps and what it sends. The short version: your labels, files and printers stay on your device, the iPhone or Mac you use AnyLabel on. AnyLabel sends us two things, on its own, so we can fix printer support: a failure report when connecting to a Bluetooth printer or printing on it goes wrong, and once a day a count of how many connections and print jobs worked or failed on each printer model. Neither includes what you printed, your files, your name, or anything that identifies you or your device.

---

## 1. Who we are

AnyLabel is developed and operated by **Abdullah Al Hadi** (publishing as Mukashi) ("we", "us"). For the purposes of the EU/UK/EEA General Data Protection Regulation (GDPR) and the California Consumer Privacy Act (CCPA/CPRA), Abdullah Al Hadi is the **data controller** for personal data handled through the app. For any privacy question, contact **mukashi.dev@gmail.com**.

---

## 2. What stays on your device

AnyLabel has no account, and we have no server that stores your labels. Everything below is kept only on your device, in the app's own storage, and the iPhone and Mac apps don't share it with each other. **We can't see any of it.**

- **Your designs and saved labels**: the text, barcodes and QR codes you enter (including links and Wi-Fi network details), dates, label sizes and folder names.
- **What you printed, when and on which printer** (the last 200 prints), so you can print a label again.
- **Files you print from**: a PDF or picture you open in AnyLabel, from Mail, Files, Photos or the share sheet, or on a Mac by opening it, dropping it on the window or pasting it, is copied into the app so a saved design or a reprint can use it. A copy that no saved design or print refers to is deleted after a day.
- **Your printers**: the name you give each one, its model, the Bluetooth name it advertises, the identifier iOS or macOS gives it for this app, the label roll loaded, its darkness and position settings, and whether its last label was cut short. For a printer with AirPrint: its make and model, its name and address on your network, the labels it says it holds, and its print head and position settings. For a printer set up on your Mac: its make and model, its name and its print queue's name there, its label roll, and its print head and position settings.
- **A list of printing errors**: the last 50 (when, which printer, what went wrong, at which label), for the printer report you can choose to send us (see section 4).
- **The printing log**: a technical record of what the app and your printers did, such as connections, the commands sent and the printer's replies, label sizes and counts, errors, and what you said about how a label came out. It holds no label text or images. It's kept in the app's cache, at most 2 MB with the oldest lines going first, and the system may clear it when space runs low. Failure reports carry its last lines (section 3).
- **Your settings**: units (inches or millimetres) and whether you've seen the welcome.

Your designs, history, files and printers are included in your device's backups, which you control: iCloud Backup or a backup on your computer for an iPhone, Time Machine or whatever backup you use for a Mac. The printing log and failure reports waiting to be sent are not backed up.

**Handled on your device.** Checking that the barcodes and QR codes on a label scan, finding the label on a shipping-label page, and checking for text too small to print all happen on your device, with Apple's Vision framework. Nothing is uploaded for it.

**On its way to your printer.** A label goes straight from your device to your printer: over Bluetooth; for a printer with AirPrint, through iOS's own printing over your network; or, for a printer set up on your Mac, through macOS and the printer's driver, over USB or your network. It never passes through us.

**On your iPhone's Lock Screen.** A longer print job on a Bluetooth printer shows its progress on the Lock Screen and in the Dynamic Island, with the design's name and the printer's name. It's shown on your iPhone only, and anyone who can see your Lock Screen can see it while the job runs and for up to 15 minutes after it finishes.

---

## 3. What's sent to us: failure reports and print counts

AnyLabel works with printers we don't have in hand, so when one goes wrong on your device, a short report is how we find out and fix it, and a daily count tells us how often each printer works.

**When.** A report goes out when connecting to a Bluetooth printer or a print job on it ends in a failure you see (the printer can't be reached, stops answering, loses the connection, runs out of labels, or sends a reply the app doesn't understand), when a dropped connection comes back on its own, or when you tell AnyLabel a label came out wrong. Never when Bluetooth is off or not allowed, when you cancel, or when you use the demo printer. Never about a printer with AirPrint or one set up on your Mac either: iOS or macOS prints those labels, and we get no report and no count of them. At most one report per connection or print job, and at most 10 a day.

**Automatically.** The report is sent on its own, without asking first, and there's no setting to turn it off: it holds nothing that identifies you, and it's how printers we don't own get fixed. If it can't be sent right away, for example while you're offline, it waits on your device for up to 7 days (at most 20 reports) and goes later. Where the GDPR applies, we rely on our legitimate interest in making AnyLabel work with your printer.

**What a report holds:**

- The app's version and build, your iPhone's or Mac's model code (such as iPhone16,2 or Mac16,8), and its iOS or macOS version.
- The printer: its model; its Bluetooth name with everything after the model hidden (so B1-G2304021 becomes B1-########); the firmware and hardware version it reports; the Bluetooth services, channels and data size it uses; and its label roll, darkness and position settings.
- What went wrong: the error, the step (such as connecting or sending), the technical cause (such as how long the app waited for a reply, or a Bluetooth error code), or what you said was wrong with the label (such as blank, faint or shifted), and at which label of how many.
- The print job: the label size, in millimetres or inches and in printer dots, the number of copies, and whether it was a test label.
- The last 300 lines of the printing log (section 2), such as when AnyLabel was opened and which version, Bluetooth turning off or on, each connection with its signal strength and how long it took, the commands sent and the printer's replies (their first 32 bytes), the amount of image data sent (as counts, never the image), and how each job went.
- The last 20 printing errors of that printer, with their dates.
- When the report was made, and a random ID made for that report alone.

**What a report never holds:** the text, barcodes, QR codes or images on your labels; your files or their names; the name you gave your printer, its Bluetooth identifier, or the serial number in its Bluetooth name; the names of other Bluetooth devices nearby (if you try to connect to a device AnyLabel doesn't know, only its Bluetooth services and channels); system error messages, which can contain file paths (only their error codes); any install, device or advertising identifier; your name, email address, contacts or location.

**Print counts.** After a day you used a printer, AnyLabel sends a count for that day, so we can tell a printer that often fails from one that's simply popular. It holds the date, the app's version and build, and the iOS or macOS version; for each printer model and firmware version you used that day, how many print jobs started, finished, failed, were cancelled or were only sent (because the printer can't say whether a label came out), how many times the connection dropped during a job, how many labels printed, how many labels you said came out clear or wrong, and what was wrong, such as blank, faint or shifted; for each model, how many connections worked and failed; and a random ID made for that count alone. Nothing else: not your iPhone's or Mac's model, not what you printed or your printers' names, and no identifier. Jobs stopped because Bluetooth is off or not allowed, the demo printer, printers with AirPrint and printers set up on your Mac aren't counted. A count is sent on its own like a report, goes once the day is over (the next time AnyLabel runs), and if it can't be sent, waits on your device for up to 7 days.

**Where it goes.** Reports and counts travel over HTTPS to our own service on Google Cloud (Cloud Run and Cloud Storage, in the United States). They're stored in a private bucket that only we can read, and deleted automatically 90 days after they arrive. The service's request logs, which would record your IP address, are switched off, so your IP address isn't kept with them. We use them only to find and fix problems with printers. The first time a printer model works, or fails in a new way, the service also emails us a short note: the printer's model and firmware version, what went wrong and why, and the versions of AnyLabel and of iOS or macOS. On the App Store, this is listed as Other Diagnostic Data, not linked to you and not used for tracking.

---

## 4. When you email us

Some screens and menus open an email to us in your email app. You see everything before you send it, and you can change or remove any of it:

- **Email support** (in Settings, or in the Help menu on a Mac) adds the app's version, and your iPhone's or Mac's model and system version.
- **Still not right?** (in Fix a bad print) attaches a printer report: the same app and device lines, the printer's model, its full Bluetooth name and identifier, its roll, darkness and position, and its last 20 printing errors. For a printer with AirPrint or one set up on your Mac, all it says about the printer is its make and model, how it's connected, its print head, roll and position: not the printer's name, its address on your network or any errors. **Share a printer report**, on a printer's page, lets you send the same report any way you choose.
- **Ask for your printer** (under My printer isn't here) adds the model you type and, if you leave Include Bluetooth details on, the Bluetooth name and services of the device you picked from the scan, plus a photo of the printer's label if you choose one.

When you write to us, we receive your email address and whatever you send, and use it only to answer you and to add support for printers. Emails are kept in our mailbox (Gmail, operated by Google) for as long as we need them to help you, and we'll delete them when you ask.

---

## 5. Permissions

- **Bluetooth**: to find label printers nearby, connect to the one you choose, and send it labels, including while your iPhone is locked during a print job. While it's looking, AnyLabel sees the names and signal strength of Bluetooth devices nearby and shows them on screen; it keeps only the printers you add.
- **Printers with AirPrint**: AnyLabel asks for no permission. iOS looks for them on your network and shows its own list, and AnyLabel learns only about the one you pick.
- **Printers set up on your Mac**: AnyLabel asks for no permission. It reads the list of printers in System Settings (their names, makes, connections and label sizes) to show it to you, keeps only the ones you add, and sends none of it.
- **Photos**: AnyLabel doesn't ask for access to your photo library. When you pick a photo to print, or to add to a printer request, Apple's photo picker gives the app only that photo.
- **Files**: AnyLabel only opens the files you send to it or pick and, on a Mac, what you drop on it or paste.

The app does not ask for your location, contacts, camera, microphone or notifications.

---

## 6. What AnyLabel doesn't do

No account, no ads and no tracking. AnyLabel includes no third-party analytics, advertising or tracking SDK, and the daily print counts (section 3) are the only numbers about its use that it sends, to us alone. It uses two open-source logging libraries, LogHub and SwiftyBeaver, only to write the printing log on your device; their sending features are off.

AnyLabel is free and has no in-app purchases.

**Crash reports from Apple.** If you share analytics with app developers (Privacy & Security → Analytics & Improvements, in Settings on an iPhone and System Settings on a Mac), Apple shares crash reports and app usage statistics for AnyLabel with us, without your name or your labels, under the [Apple Privacy Policy](https://www.apple.com/legal/privacy/).

We do **not** sell your personal information, and we do not share it for cross-context behavioural advertising (as those terms are defined under the CCPA/CPRA).

---

## 7. Who we share data with

The only third party that receives failure reports and print counts is **Google**, which runs the service and storage that keep them (Google Cloud) as our processor, under the [Google Cloud Data Processing Addendum](https://cloud.google.com/terms/data-processing-addendum) and the [Google Privacy Policy](https://policies.google.com/privacy). Emails you send us are held by Gmail, also Google. Apple handles app downloads, iCloud backups and, if you allow it, crash reports, under the [Apple Privacy Policy](https://www.apple.com/legal/privacy/). We may also disclose information where required by valid legal process.

Failure reports and print counts are stored in the **United States**. For users in the EEA, UK or Switzerland, transfers rely on the Standard Contractual Clauses in Google's terms.

---

## 8. How long we keep it

- **On your device**: designs, files and printers until you delete them. History keeps the last 200 prints. The printing log stays under 2 MB, and the system may clear it at any time.
- **When you delete the app**: an iPhone removes everything it kept. A Mac leaves it in your Library folder; to remove it too, choose Go → Go to Folder in Finder, type `~/Library/Containers`, and move the folder called AnyLabel (or `dev.mukashi.anylabel`) to the Trash.
- **Failure reports and print counts waiting to be sent**: at most 7 days on your device. Today's print count stays on your device until the day is over.
- **Failure reports and print counts we receive**: deleted automatically 90 days after they arrive. We keep the short notes about them (section 3) in our mailbox, and a list of which printer models have worked and failed. Neither says who or which device they came from.
- **Emails**: for as long as we need them to help you; ask us to delete them any time.

---

## 9. Your rights and choices

- **Delete** a design, a print from history or a printer in the app, or everything the app keeps by deleting it, as section 8 explains.
- **Failure reports and print counts** have no switch, as section 3 explains. The demo printer, printers with AirPrint and printers set up on your Mac never send either.
- **Access or erasure** under the GDPR, the CCPA/CPRA or similar laws: email **mukashi.dev@gmail.com**. Failure reports carry no identifier, so we can't tell which ones are yours; if you tell us roughly when the failure happened and the printer's model, we'll find the matching reports and delete them. Print counts hold only numbers for each printer model, so they can't be told apart by person.
- **Lodge a complaint** with your local data-protection authority if you're in the EEA, the UK or Switzerland, though we'd appreciate the chance to help first.

---

## 10. Children's privacy

AnyLabel is a general-audience app and is not directed to children under 13 (or the minimum age in your country). We do not knowingly collect personal information from children. If you believe a child has provided us information, email **mukashi.dev@gmail.com** and we will delete it.

---

## 11. Security

- What AnyLabel keeps is stored in the app's sandbox on your device. iOS encrypts it when your iPhone has a passcode, and macOS does when FileVault is on.
- Failure reports travel over HTTPS (TLS) to a private storage bucket. Our service can only add reports to it, not read them, and only we can read the bucket.
- No method is perfectly secure, but we keep what we collect deliberately small, and we will notify you of a breach as required by law.

---

## 12. Changes & contact

If we change this policy, the new version replaces this page and the "Effective date" above is updated; material changes are noted in the app's release notes. This policy applies alongside our [Terms of Use](terms.html).

Questions, requests, or complaints: **mukashi.dev@gmail.com**.

---

© 2026 Abdullah Al Hadi (Mukashi). AnyLabel.
