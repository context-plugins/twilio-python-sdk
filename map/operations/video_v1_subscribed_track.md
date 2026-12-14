<!-- Generated file — do not edit; regenerated with the SDK. -->

# VideoV1SubscribedTrack — operations

Accessor: `client.video_v1_subscribed_track` · Source: `twilio_sdk/apis/video_v1_subscribed_track.py` · 2 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.video_v1_subscribed_track.fetch_room_participant_subscribed_track

- **Route**: `GET /v1/Rooms/{RoomSid}/Participants/{ParticipantSid}/SubscribedTracks/{Sid}`
- **Auth**: `account_sid_auth_token`
- **Server**: `default_twilio_video`
- **Signature**: `def fetch_room_participant_subscribed_track(room_sid: str, participant_sid: str, sid: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `room_sid`, `participant_sid`, `sid`
- **Params**: `room_sid` — path `RoomSid` · `participant_sid` — path `ParticipantSid` · `sid` — path `Sid`
- **Returns (parsed)**: `VideoV1RoomRoomParticipantRoomParticipantSubscribedTrack`
- **Returns (raw)**: `ApiResult[VideoV1RoomRoomParticipantRoomParticipantSubscribedTrack, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `VideoV1RoomRoomParticipantRoomParticipantSubscribedTrack` | `twilio_sdk/models/video_v1_room_room_participant_room_participant_subscribed_track.py` |

### client.video_v1_subscribed_track.list_room_participant_subscribed_track

- **Route**: `GET /v1/Rooms/{RoomSid}/Participants/{ParticipantSid}/SubscribedTracks`
- **Auth**: `account_sid_auth_token`
- **Server**: `default_twilio_video`
- **Signature**: `def list_room_participant_subscribed_track(room_sid: str, participant_sid: str, *, page_size: int | None = None, page: int | None = None, page_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `room_sid`, `participant_sid`
- **Params**: `room_sid` — path `RoomSid` · `participant_sid` — path `ParticipantSid` · `page_size` — query `PageSize` · `page` — query `Page` · `page_token` — query `PageToken`
- **Returns (parsed)**: `ListRoomParticipantSubscribedTrackResponse`
- **Returns (raw)**: `ApiResult[ListRoomParticipantSubscribedTrackResponse, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ListRoomParticipantSubscribedTrackResponse` | `twilio_sdk/models/list_room_participant_subscribed_track_response.py` |

