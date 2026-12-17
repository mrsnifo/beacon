from enum import StrEnum

class ReportReason(StrEnum):
    APP = 'app'
    WEBSITE = 'website'
    LOGIN = 'login'
    CONNECTION = 'connection'
    SERVER = 'server'
    FEED = 'feed'
    POSTING = 'posting'
    NOTIFICATIONS = 'notifications'
    OTHER = 'other'