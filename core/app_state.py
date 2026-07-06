from dataclasses import dataclass, field
import pandas as pd

#Uygulamanın hafızası.
@dataclass
class AppState:
    # current df ya bir dataframe olacak yada none ama başlangıç değeri none olsun demek
    # bunu if kullanıp dosya var mı yokmu onu kontrol edebilmek adına yapıyoruz aslında
    current_df : pd.DataFrame | None = None
    original_df : pd.DataFrame | None = None
    current_file_path: str | None = None

    current_summary: dict = field(default_factory=lambda: {
        "rows": 0,
        "columns": 0,
        "missing_values": 0,
        "duplicate_values": 0,
        "file_size": 0,
    })

    current_data_types: list = field(default_factory=list)