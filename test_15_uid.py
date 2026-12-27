import time


def test_uid(port_serie):
    port_serie.reset_input_buffer()
    port_serie.write(b"u")
    time.sleep(0.5)
    uid = port_serie.readline().decode(errors="ignore").strip()
    print(f"UID reçu: {uid}")
    assert uid, "Aucun UID reçu"