def test_sold_out_record():
    result = {
        "checkin_date": "2026-12-08",
        "checkout_date": "2026-12-09",
        "room_category": "",
        "rooms_available": 0,
        "availability_source": "sold_out_message",
        "min_price_inr": "",
        "status": "sold_out",
        "room_type_id": "",
        "scarcity_message": "No availability message shown",
        "is_capped": "",
        "rate_plan_count": 0,
        "error_detail": ""
    }

    assert result["status"] == "sold_out"
    assert result["rooms_available"] == 0

    print("Sold-out test passed!")


test_sold_out_record()