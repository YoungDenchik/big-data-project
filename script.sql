create table anamnesis(
  case_id CHAR(50) PRIMARY KEY,
  disease CHAR(500),
  age INT,
  gender CHAR(50),
  medical_history CHAR(1000),
  final_diagnosis CHAR(500),
  treatment CHAR(500),
  additional_info CHAR(500),
  origin CHAR(50)
)