from typing import TypedDict, Annotated, Optional
from enum import Enum
import operator


class TaskStatus(Enum):
    PENDING = "pending"
    RUNNING = "running"
    PASSED = "passed"
    FAILED = "failed"
    ROLLED_BACK = "rolled_back"


class TaskPhase(Enum):
    INTAKE = "intake"
    PLANNING = "planning"
    QA_WRITING = "qa_writing"
    CODING = "coding"
    VERIFYING = "verifying"
    RECOVERY = "recovery"


class GlobalState(TypedDict):
    # Task identity
    task_id: str
    issue_url: str

    # Specification — immutable after creation
    spec_document: Optional[str]
    spec_hash: Optional[str]

    # Progress tracking
    status: TaskStatus
    current_phase: TaskPhase
    retry_count: int

    # Codebase tracking
    modified_files: Annotated[list[str], operator.add]
    last_good_commit: Optional[str]

    # Test results
    test_file_path: Optional[str]
    passed_tests: Annotated[list[str], operator.add]
    failed_tests: Annotated[list[str], operator.add]