import json
from pathlib import Path
from typing import Dict, Any, Union
from datetime import datetime, date


# Support both Docker and local development paths
DOCKER_STATE_FILE = Path("/opt/airflow/scripts/state/generator_state.json")
LOCAL_STATE_FILE = Path(__file__).parent / "generator_state.json"

# Use Docker path if running in container, otherwise use local path
DEFAULT_STATE_FILE = (
    DOCKER_STATE_FILE if DOCKER_STATE_FILE.parent.exists() else LOCAL_STATE_FILE
)


def _normalize_date(date_input: Union[str, date]) -> str:
    """Convert date object or string to YYYY-MM-DD string format."""
    if isinstance(date_input, str):
        return date_input
    elif isinstance(date_input, date):
        return date_input.strftime("%Y-%m-%d")
    elif isinstance(date_input, datetime):
        return date_input.strftime("%Y-%m-%d")
    else:
        raise TypeError(f"Expected str or date, got {type(date_input)}")


class StateManager:
    """Manages persistent state for ID tracking and last process dates."""

    def __init__(self, state_file: Path = None):
        if state_file is None:
            state_file = DEFAULT_STATE_FILE
        self.state_file = state_file
        self.state = self._load()

    def _load(self) -> Dict[str, Any]:
        """Load state from JSON file."""
        if self.state_file.exists():
            try:
                with open(self.state_file, "r") as f:
                    return json.load(f)
            except (json.JSONDecodeError, IOError):
                return self._default_state()
        return self._default_state()

    def _default_state(self) -> Dict[str, Any]:
        """Return default state structure."""
        return {
            "last_customer_id": 0,
            "last_product_id": 0,
            "last_order_id": 0,
            "last_order_item_id": 0,
            "last_employee_id": 0,
            "last_store_id": 0,
            "last_payment_id": 0,
            "last_process_date": None,
            "all_customer_ids": [],
            "inactive_customer_ids": [],
            "metadata": {
                "created_at": datetime.now().isoformat(),
                "last_updated": datetime.now().isoformat(),
            },
        }

    def save(self):
        """Save state to JSON file."""
        self.state["metadata"]["last_updated"] = datetime.now().isoformat()
        self.state_file.parent.mkdir(parents=True, exist_ok=True)
        with open(self.state_file, "w") as f:
            json.dump(self.state, f, indent=2)

    def get_next_id(self, id_type: str) -> int:
        """Get the next ID for a given type."""
        key = f"last_{id_type}_id"
        if key not in self.state:
            self.state[key] = 0
        self.state[key] += 1
        return self.state[key]

    def set_id(self, id_type: str, id_value: int):
        """Set the last ID for a given type."""
        self.state[f"last_{id_type}_id"] = id_value

    def get_last_id(self, id_type: str) -> int:
        """Get the last ID for a given type."""
        return self.state.get(f"last_{id_type}_id", 0)

    def set_last_process_date(self, date_input: Union[str, date]):
        """Set the last processed date.

        Args:
            date_input: Date string (YYYY-MM-DD) or date object
        """
        date_str = _normalize_date(date_input)
        self.state["last_process_date"] = date_str

    def get_last_process_date(self) -> str:
        """Get the last processed date.

        Returns:
            Date string in YYYY-MM-DD format, or None if not set
        """
        return self.state.get("last_process_date")

    def add_customer_id(self, customer_id: int):
        """Track a customer ID as active."""
        if customer_id not in self.state["all_customer_ids"]:
            self.state["all_customer_ids"].append(customer_id)

    def add_inactive_customer(self, customer_id: int):
        """Track a customer ID as inactive."""
        if customer_id not in self.state["inactive_customer_ids"]:
            self.state["inactive_customer_ids"].append(customer_id)

    def get_active_customers(self):
        """Get list of active customer IDs."""
        return [
            cid
            for cid in self.state["all_customer_ids"]
            if cid not in self.state["inactive_customer_ids"]
        ]

    def get_all_customers(self):
        """Get list of all customer IDs."""
        return self.state["all_customer_ids"]

    def reset(self):
        """Reset state to default."""
        self.state = self._default_state()
        self.save()
