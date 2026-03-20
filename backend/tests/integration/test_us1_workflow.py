from __future__ import annotations

from io import BytesIO


def test_end_to_end_mission_creation_and_upload_workflow(client, auth_headers) -> None:
    session_response = client.post(
        "/api/v1/sessions",
        headers=auth_headers,
        json={
            "label": "Campo Leste / 2026-03-19",
            "date_start": "2026-03-19T10:00:00Z",
            "location": "Pasto Norte",
            "lighting_condition": "sunny",
        },
    )
    assert session_response.status_code == 201
    session_id = session_response.json()["id"]

    animal_response = client.post(
        "/api/v1/animals",
        headers=auth_headers,
        json={"field_tag": "BOV-001", "name": "Aurora", "breed": "Nelore", "sex": "F"},
    )
    assert animal_response.status_code == 201

    mission_response = client.post(
        "/api/v1/missions",
        headers=auth_headers,
        json={
            "session_id": session_id,
            "platform_name": "Mavic 3 Enterprise",
            "altitude_agl_m": 30,
            "velocity_mps": 4,
            "fps": 30,
            "resolution_width": 3840,
            "resolution_height": 2160,
        },
    )
    assert mission_response.status_code == 201
    assert mission_response.json()["status"] == "metadata_pending"

    mission_id = mission_response.json()["id"]
    files = {"file": ("mission.mp4", BytesIO(b"fake-video"), "video/mp4")}
    upload_response = client.post(
        "/api/v1/assets/upload",
        headers=auth_headers,
        data={"flight_mission_id": mission_id},
        files=files,
    )
    assert upload_response.status_code == 202
    assert upload_response.json()["metadata_status"] == "pending_review"

    assets_response = client.get("/api/v1/assets", headers=auth_headers)
    assert assets_response.status_code == 200
    assert len(assets_response.json()) == 1


def test_complete_mission_marks_uploaded_asset_as_complete(client, auth_headers) -> None:
    session_response = client.post(
        "/api/v1/sessions",
        headers=auth_headers,
        json={
            "label": "Campo Oeste / 2026-03-20",
            "date_start": "2026-03-20T09:30:00Z",
        },
    )
    session_id = session_response.json()["id"]

    mission_response = client.post(
        "/api/v1/missions",
        headers=auth_headers,
        json={
            "session_id": session_id,
            "platform_name": "Matrice 30",
            "sensor_name": "Zenmuse",
            "gimbal_mode": "stabilized",
            "altitude_agl_m": 22,
            "velocity_mps": 2.5,
            "fps": 60,
            "resolution_width": 1920,
            "resolution_height": 1080,
        },
    )
    mission_id = mission_response.json()["id"]

    files = {"file": ("mission.mp4", BytesIO(b"more-fake-video"), "video/mp4")}
    upload_response = client.post(
        "/api/v1/assets/upload",
        headers=auth_headers,
        data={"flight_mission_id": mission_id},
        files=files,
    )

    assert upload_response.status_code == 202
    assert upload_response.json()["metadata_status"] == "complete"
