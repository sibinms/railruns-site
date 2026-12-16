---
permalink: /privacy
last_modified: 2026-12-16
title: Privacy policy
description: "How RailRuns handles your data: what stays on your phone, what is sent to answer your questions, who else sees it, how long it is kept and your rights. No accounts, no ads, no tracking."
hero: privacy
hero_title: Privacy policy
hero_em: Your trips stay on your phone.
hero_lede: "No account, no ads and no tracking. Here is what RailRuns sends, who sees it and how long it is kept."
---

**Effective date:** 16 December 2026  
**Last updated:** 16 December 2026

## 1. Who we are

RailRuns is an independent railway information and travel utility app developed in India.

This Privacy Policy explains how RailRuns handles information when you use our iPhone app, Android app or website at [https://railruns.com](https://railruns.com).

In this policy, "RailRuns", "we", "us" and "our" refer to the organisation or individual responsible for operating the RailRuns service.

**Data protection contact:** info@railruns.com

We determine how and why the information described in this policy is processed. Where applicable under India's Digital Personal Data Protection Act, 2023 (DPDP Act), we act as the Data Fiduciary.

## 2. Our approach to privacy

RailRuns is designed to work without requiring an account or sign-in.

Our privacy principles are simple:

- No account registration or mandatory sign-in.
- No advertising or advertising identifiers.
- No behavioural advertising or cross-app tracking.
- No analytics SDKs or third-party tracking tools.
- Saved tickets, trips, searches, alarms and settings remain on your device.
- We send only the information necessary to answer a request or maintain a train alarm.
- We do not sell personal data or share it for advertising purposes.

Some information is necessarily processed when your device communicates with our servers or third-party services. We explain this below.

## 3. Information stored on your device

The following information is stored locally on your phone:

- Saved train tickets and trips.
- Recent train searches.
- Train alarms and wake-up reminders.
- App preferences and settings.

We do not routinely upload this information to our servers.

### Ticket information from SMS

If you choose to paste a railway ticket SMS into RailRuns, the app reads the message to identify journey information, such as:

- Train number and name.
- Journey date.
- Boarding and destination stations.
- Travel class.
- Coach and seat details.

The extraction takes place on your device.

RailRuns does not retain the original SMS or passenger names as part of this extraction process. The extracted ticket information is stored locally on your device.

### Your location: "I'm on this train"

From version 1.4, you can tap "I'm on this train" while you travel. The app then uses your phone's location to show the next station, how far it is and how late the train is, and to move your wake-up alarm. It works without internet.

- It starts only when you tap the button. The app explains it before your phone asks for permission.
- It continues while your phone is locked or RailRuns is not on screen, so the alarm can follow the train. Your phone shows that location is in use, and a card or notification with a Stop button stays visible (on Android, if you allow notifications).
- It stops when you reach your station, when you tap Stop, or by itself if the trip has clearly ended.
- Your location is processed only on your phone. It is not sent to us or to anyone else, and it is not saved, not even on your phone.

To work without internet, the app keeps the routes and timetables of trains you looked up recently on your phone.

You can refuse this permission, or turn it off later in your phone's settings. Everything else in RailRuns works without it.

### Device backups

Deleting the RailRuns app removes its locally stored application data, subject to your device's backup and operating-system behaviour.

On Android, RailRuns does not intentionally include its locally stored ticket and trip information in phone backups.

On iPhone, some app data may be included in your personal iPhone or iCloud backup, depending on your device settings. RailRuns cannot access your personal iCloud backups.

## 4. Information sent to our servers

When you request information or configure a train alarm, the app communicates with our backend servers.

Our servers are hosted on Google Cloud infrastructure in Mumbai, India.

The following information may be processed:

| Information | Why we process it | Retention |
|---|---|---|
| Train numbers, station codes and journey dates | To retrieve train information and answer your search | Temporarily cached in server memory, generally for a few minutes to a few days |
| PNR numbers | To retrieve the status of a railway reservation | Processed as part of the request and not intentionally stored, cached or written to our application logs |
| Train number and journey date associated with an alarm | To keep an alarm updated when a train is delayed | Temporarily processed using the same caching arrangements as train information requests |
| IP address | To establish network connections, protect the service and prevent abuse | Processed in server memory, usually for about a day or until the server restarts; Google Cloud infrastructure logs may retain IP information for approximately 30 days |
| Technical crash and error reports | To identify and resolve application problems | Approximately 30 days in our server logs |
| App platform (iOS or Android) | To identify the appropriate app version and provide the relevant app store link | Not intentionally retained |
{: .stack-table .t-data}

Retention periods above describe our intended application-level handling. Infrastructure providers may retain certain operational records under their own applicable retention policies.

### PNR privacy

When you check a PNR:

1. Your PNR is transmitted securely to our backend.
2. Our backend passes it to our railway data provider to retrieve the reservation status.
3. The PNR is not placed in a URL or query string.
4. We do not intentionally store the PNR in our application database, cache or application logs.

The railway data provider processes the PNR to retrieve the requested railway information. Its handling of the request is also subject to the applicable arrangements and policies governing that service.

We recommend avoiding the sharing of PNRs in screenshots, feedback messages or support requests.

### IP addresses and technical information

Internet communication necessarily involves network information, including your device's IP address.

We use this information primarily for service delivery, security, rate limiting and abuse prevention.

Our application logs use a scrambled or pseudonymised tag instead of displaying your original IP address.

However, infrastructure-level logs maintained by our hosting provider may contain IP addresses. Therefore, we cannot claim that IP addresses are never processed or retained by our infrastructure providers.

## 5. Information you choose to send us

Certain features allow you to voluntarily submit information.

### Report a problem or suggest an idea

When you use the reporting feature in Settings, we may receive:

- The title and description you enter.
- A screenshot, if you choose to attach one.
- App version.
- Operating system version.
- Phone model.

The technical information may be disabled using the relevant option in the reporting form.

These details are transmitted only when you tap the Send button.

### Suggest a station improvement

When you suggest a correction or improvement to station information, we receive:

- The station concerned.
- The suggestion or information you provide.
- Whether you use the iPhone or Android app.

This applies to suggestions sent from the app. The "Suggest a change" link on our website's station pages opens a public GitHub project instead. Anything you post there, including your GitHub username, is public.

### Email us

When you write to info@railruns.com, we receive your email address, your message and anything you attach. Our email provider, Hostinger, handles these emails for us. We keep them only for as long as reasonably necessary to answer you and resolve the matter.

### Where these submissions are stored

Feedback and station suggestions sent from the app are stored in a private GitHub repository accessible only to authorised RailRuns maintainers.

GitHub may process or store this information on infrastructure located outside India, including in the United States.

We retain submissions only for as long as reasonably necessary to investigate, resolve or act on them, maintain relevant records, or address related issues.

If we incorporate a station suggestion into our public station information, we use the corrected factual information rather than publishing your original private message.

### Please avoid sharing sensitive information

Do not include the following in feedback or screenshots unless strictly necessary:

- Passenger names.
- Phone numbers.
- PNR numbers.
- Personal identification documents.
- Payment information.
- Other sensitive personal information.

We may not be able to prevent personal information from being included in a screenshot or message you voluntarily submit.

## 6. Information we do not collect

RailRuns does not intentionally collect the following information through its normal app functionality:

- Your name.
- Your email address or phone number, unless you write to us.
- Your contacts.
- Your location. "I'm on this train" uses it only on your phone, and we never receive it.
- Your advertising identifier.
- Your browsing history outside RailRuns.
- Your camera or microphone recordings.
- Your general photo library.

RailRuns does not request access to your contacts, camera or microphone.

The app only processes screenshots or pictures that you explicitly choose to submit or save.

We do not use advertising networks, behavioural advertising tools or cross-app tracking technologies.

Please note that certain information, such as IP addresses and voluntarily submitted support messages, may still constitute personal data depending on the circumstances.

## 7. Third-party services

RailRuns uses selected third-party services to operate its features.

These services may process information necessary to provide their respective functionality.

| Service provider | Information or access | Purpose |
|---|---|---|
| Google Cloud | Requests sent to our backend and associated technical metadata | Hosting and operating our servers |
| Licensed Indian railway data provider | Train numbers, station codes, dates and PNRs where applicable | Retrieving railway information |
| GitHub | Feedback, station suggestions and associated screenshots; website content | Private submission storage and website hosting |
| Hostinger | Emails you send to info@railruns.com | Email hosting |
| Apple Maps / relevant map service | IP address and the map area requested by your device | Displaying maps on iPhone |
| OpenStreetMap-based map service | IP address and the map area requested by your device | Displaying maps on Android |
| Apple and Google app stores | Download statistics and eligible diagnostic information | App distribution and developer reporting |
{: .stack-table .t-providers}

The precise map service depends on the platform and map configuration used by the app.

### Third-party service providers

We use third-party providers to deliver specific services on our behalf.

Where a provider processes information on our behalf, we seek to ensure that appropriate contractual and security arrangements are in place.

Some third-party services may process information outside India. Their own privacy and data handling practices may also apply.

We do not authorise these providers to use information received on our behalf for independent advertising purposes.

## 8. Links and services opened from RailRuns

RailRuns may provide shortcuts to external services, including:

- Official Indian Railways PNR enquiry.
- Rail Madad complaint portal.
- Station telephone numbers.
- External map and navigation services.

When you open an external service, its own privacy policy and terms apply.

RailRuns does not control how those services collect or process information.

When you open the official PNR enquiry page, RailRuns may copy your PNR to your device's clipboard to make it easier for you to paste it into the official website.

The PNR is copied locally and is not transmitted to RailRuns as part of this clipboard action.

## 9. App permissions

RailRuns requests permissions only when they are necessary for a feature you choose to use.

### Alarms and notifications

If you configure a wake-up alarm, the app may request:

- Alarm permissions on supported iOS versions.
- Notification permissions on earlier iOS versions.
- Notification permissions on Android 13 and later.
- Alarms & reminders permission on supported Android versions.

These permissions allow alarms to function on your device.

RailRuns does not use push notification services to send promotional or advertising notifications.

On Android, "I'm on this train" also uses a notification, to show the next station and the Stop button.

### Location

Requested only when you use "I'm on this train", and used only while it is on. See section 3.

### Start after device restart (Android)

The Android app may use the relevant system permission to restore alarms after your device restarts.

No additional personal information is sent to our servers for this purpose.

### Photos (iPhone)

If you choose Save Image, the app may request permission to add the selected ticket or train image to your Photos library.

This does not give RailRuns access to your entire photo library.

### Clipboard

RailRuns reads clipboard contents only when you explicitly tap a Paste button.

When RailRuns copies a PNR to the clipboard, the copied content remains on your device and is automatically cleared after approximately 10 minutes.

On supported Android versions, the clipboard preview is also suppressed.

## 10. Data security

We take reasonable technical and organisational measures to protect information processed through RailRuns.

These measures include:

- HTTPS-encrypted communication between the apps and our backend.
- Keeping railway data provider API credentials on the server rather than embedding them in the mobile applications.
- Restricting access to production infrastructure, application logs and private repositories to authorised maintainers.
- Using pseudonymised identifiers in application logs where applicable.
- Limiting the collection and retention of information to what is necessary for the relevant functionality.

No internet-based service can guarantee absolute security.

If a security incident involving personal data occurs, we will take appropriate steps to investigate, contain and address it and provide notifications where required by applicable law.

## 11. Data retention and deletion

We retain information only for as long as reasonably necessary for the purposes described in this policy.

Our general retention approach is:

- Local tickets, trips, alarms and settings remain on your device until you delete them or remove the app, subject to device backup behaviour.
- Temporary train-search information is cached only for the period necessary to support the service.
- PNRs are not intentionally stored in our application databases, caches or application logs.
- IP information is retained only for the limited operational and security purposes described above, subject to infrastructure provider retention.
- Technical crash and error logs are generally retained for approximately 30 days.
- Feedback and station suggestions are retained until the relevant matter has been resolved and the information is no longer needed, subject to legitimate recordkeeping requirements.

You can delete locally stored information by deleting individual records within the app or removing the app from your device.

You can request deletion of a feedback submission or station suggestion by contacting us.

## 12. Your privacy rights

Depending on applicable law and its commencement, you may have rights relating to your personal data.

Under India's Digital Personal Data Protection Act, 2023, these include:

- **Right to access:** Request information about the personal data being processed and the relevant processing activities.
- **Right to correction:** Request correction of inaccurate or misleading personal data.
- **Right to erasure:** Request deletion of personal data where applicable.
- **Right to grievance redressal:** Raise a privacy complaint with us.
- **Right to nominate:** Nominate another person to exercise your rights in the event of your death or incapacity.
- **Right to withdraw consent:** Where processing is based on consent, withdraw it through an accessible method.

To exercise a privacy right, contact:

**Email:** info@railruns.com  
**Subject:** Privacy Request – RailRuns

Please describe your request and provide enough information to help us identify the relevant submission or interaction.

Since RailRuns does not require accounts or maintain user profiles, we may not be able to identify a particular person from a request alone. We may ask you to identify the relevant feedback submission, for example by providing its title and approximate submission date.

We will handle requests within the period required by applicable law. As an internal service target, we aim to respond within 30 days.

If you are dissatisfied with our response, you may approach the Data Protection Board of India through the applicable complaint process.

## 13. Children's privacy

RailRuns is a general railway information and travel utility app. It is not specifically designed or marketed for children under the age of 18.

We do not intentionally request personal information from children.

If you believe that a child has submitted personal information to us through a feedback or support feature, please contact info@railruns.com.

We will review the request and take appropriate steps, including deletion where required by applicable law.

## 14. Website privacy

The website [https://railruns.com](https://railruns.com) is designed to operate without advertising cookies, behavioural analytics or advertising trackers.

The website is hosted using GitHub Pages.

GitHub's hosting infrastructure may maintain standard server and security logs, which can include visitors' IP addresses and request information.

These logs are processed for infrastructure security, service operation and abuse prevention under the applicable provider arrangements.

Links to OpenStreetMap, Google Maps and other external services are governed by the respective providers' privacy policies.

## 15. International data processing

RailRuns primarily operates its backend infrastructure in Mumbai, India.

However, certain third-party providers, including GitHub, may process or store information outside India.

Where personal data is processed internationally, we will take appropriate steps to comply with applicable Indian data protection requirements, including any restrictions or conditions imposed by the Government of India.

## 16. Changes to this Privacy Policy

We may update this Privacy Policy when:

- New app features are introduced.
- Our technical infrastructure or service providers change.
- Applicable laws or regulatory requirements change.
- Our data processing practices are updated.

The latest version will be published on this page with an updated effective date.

If a change materially affects how personal data is collected or used, we will provide an appropriate notice through the app or another suitable communication channel before implementing the change, where required.

## 17. Independent service disclaimer

RailRuns is an independently developed railway information application.

It is not affiliated with, endorsed by or officially connected to:

- Indian Railways.
- Indian Railway Catering and Tourism Corporation (IRCTC).
- Any Indian government railway department or authority.

Railway schedules, train locations, platform information, seat availability and fares are obtained from a licensed commercial Indian railway data provider.

Information may occasionally be delayed, incomplete or inaccurate.

Always verify important travel information through official Indian Railways channels before making travel decisions.

## 18. Contact us

For privacy-related questions, requests, complaints or concerns, contact:

**RailRuns Privacy Team**

Email: info@railruns.com  
Website: https://railruns.com

We welcome feedback and will make reasonable efforts to address privacy concerns promptly.

---

© 2026 RailRuns. All rights reserved.
