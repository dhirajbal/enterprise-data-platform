{% macro current_record(record_type='RECORD_TYPE') %}

{{ record_type }} <> 'DELETE'

{% endmacro %}