from __future__ import annotations

from typing import Optional

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file='.env',
        env_file_encoding='utf-8',
        extra='ignore'
    )

    selenoid_url: str = Field(..., alias='SELENOID_URL')
    selenoid_user: str = Field(..., alias='SELENOID_USER')
    selenoid_password: str = Field(..., alias='SELENOID_PASSWORD')

    base_url: str = Field('https://demoqa.com', alias='BASE_URL')
    browser: str = Field('chrome', alias='BROWSER')
    browser_version: str = Field('128.0', alias='BROWSER_VERSION')
    window_size: str = Field('1920,1080', alias='WINDOW_SIZE')
    timeout: int = Field(30, alias='TIMEOUT')

    hold_browser_open: bool = Field(False, alias='HOLD_BROWSER_OPEN')
    save_page_source_on_failure: bool = Field(True, alias='SAVE_PAGE_SOURCE_ON_FAILURE')

    @property
    def driver_remote_url(self) -> str:
        return f'https://{self.selenoid_user}:{self.selenoid_password}@{self.selenoid_url}'

    @property
    def window_width(self) -> int:
        return int(self.window_size.split(',')[0])

    @property
    def window_height(self) -> int:
        return int(self.window_size.split(',')[1])


settings = Settings()