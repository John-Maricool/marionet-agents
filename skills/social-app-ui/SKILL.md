---
name: social-app-ui
description: UI and UX patterns for social and community apps — feeds, posting and media upload, comments, chat, notifications, profiles, and safety tools, without manipulative design. Use when designing or building social, community, chat or creator features.
---

# Social app UI

## Feed
- Cards with a consistent structure: author, time, content, media, actions. Keep the action row (like, comment, share, save) in the same place every time.
- Infinite scroll with prefetching and skeleton placeholders; a visible "new posts" pill instead of jumping the feed.
- Media: fixed aspect-ratio containers so the feed doesn't jump while images load; compressed thumbnails first.
- Empty feed for new users: suggest people or topics to follow.

## Posting
- Composer opens fast with the keyboard ready; drafts saved automatically.
- Media upload shows progress per item, allows cancel, and survives poor networks (retry, upload in background).
- Show the post immediately as "posting…" (optimistic UI) and mark it clearly if it fails, with retry.

## Comments and reactions
- Threaded replies limited to one or two levels on mobile; "view more replies" for the rest.
- Reactions are instant (optimistic) and reversible.

## Chat
- Message states: sending, sent, delivered, read, failed (with retry).
- Group consecutive messages; date separators; typing indicator; jump to latest.
- Works offline: queue messages and send when back online.

## Notifications
- Group by type ("Ada and 12 others liked your post"); let users control each type.
- In-app inbox mirrors push notifications; tapping goes to the exact item.

## Profiles
- Clear identity (photo, name, handle, short bio), counts, and the main action (follow, message).
- Privacy controls visible: who can see posts, message me, tag me.

## Safety (required, not optional)
- Report and block from every post, comment, profile and chat, in at most two taps.
- Mute words and accounts; hide sensitive media behind a tap.
- Clear rules and feedback after a report.

## Engagement without manipulation
- No fake urgency, hidden unsubscribe, or notifications designed to pull people back with no real content.
- Offer "you're all caught up" and usage controls where relevant.

## Performance
- Lists virtualised; images cached; avoid autoplaying video on mobile data by default.

## Checklist
- [ ] Feed doesn't jump while loading; new-posts pill
- [ ] Upload progress, retry and offline handling
- [ ] Message states including failed
- [ ] Report/block within two taps everywhere
- [ ] Notification controls per type
