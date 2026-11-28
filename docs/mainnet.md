# Contrato TraceRegistry en Mainnet (Soroban)

Contrato ID: $CONTRACT_ID

Este contrato almacena de forma inmutable las firmas de investigaciones generadas por CryptoTrace Insight.

### 1. egister_trace(id, hash)
*   **Qué hace:** Registra un nuevo ID de investigación con su hash de datos.
*   **Frontend:** Pestaña "Registro Mainnet", botón "1. Registrar" (Línea 70 de pp.py).
*   **Contrato:** Línea 9 de lib.rs.

### 2. update_trace(id, new_hash)
*   **Qué hace:** Actualiza el hash de una investigación existente.
*   **Frontend:** Pestaña "Registro Mainnet", botón "2. Actualizar" (Línea 73 de pp.py).
*   **Contrato:** Línea 12 de lib.rs.

### 3. erify_trace(id)
*   **Qué hace:** Verifica si un ID de investigación ya existe en la red.
*   **Frontend:** Pestaña "Registro Mainnet", botón "3. Verificar" (Línea 76 de pp.py).
*   **Contrato:** Línea 15 de lib.rs.

### 4. dd_tag(id, tag)
*   **Qué hace:** Añade una etiqueta forense (ej. "Sospechoso") a una investigación.
*   **Frontend:** Pestaña "Registro Mainnet", botón "4. Etiquetar" (Línea 79 de pp.py).
*   **Contrato:** Línea 18 de lib.rs.

### 5. delete_trace(id)
*   **Qué hace:** Elimina una investigación del registro.
*   **Frontend:** Pestaña "Registro Mainnet", botón "5. Eliminar" (Línea 82 de pp.py).
*   **Contrato:** Línea 21 de lib.rs.
