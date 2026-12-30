from typing import Literal

from pydantic import AwareDatetime, BaseModel, ConfigDict, Field


class CpuUsageResult(BaseModel):
    """CPU utilization and the context needed to interpret it."""

    model_config = ConfigDict(
        extra="forbid",
        allow_inf_nan=False,
    )

    target: str = Field(min_length=1)
    scope: Literal["host", "container"]
    data_source: Literal["sample", "live"]
    observed_at: AwareDatetime
    usage_percent: float = Field(ge=0, le=100)
    sample_seconds: float = Field(gt=0)
