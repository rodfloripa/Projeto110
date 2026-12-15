from config.settings import Settings

def test_settings_carrega():
    s = Settings(OPENAI_API_KEY="sk-proj-teste")
    assert s.MODEL_NAME == "gpt-4o"
    assert s.TEMPERATURE == 0.2
