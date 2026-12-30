from typing import Literal

from pydantic import AwareDatetime, BaseModel, ConfigDict, Field


class CpuUsageResult(BaseModel):
    """CPU utilization and the context needed to interpret it."""

    model_config = ConfigDict(
        extra="forbid",
        allow_inf_nan=False,
    )

    target: str = Field(
        min_length=1,
        description="The machine or container the result describes; cannot be empty.",
    )
    scope: Literal["host", "container"] = Field(
        description="Whether we measured a host or a container.",
    )
    data_source: Literal["sample", "live"] = Field(
        description="Whether the values are sample data or a live observation.",
    )
    observed_at: AwareDatetime = Field(
        description="Observation time, including timezone information.",
    )
    usage_percent: float = Field(
        ge=0,
        le=100,
        description="Overall CPU utilization, from 0 to 100.",
    )
    sample_seconds: float = Field(
        gt=0,
        description="The positive interval over which CPU utilization was measured.",
    )
