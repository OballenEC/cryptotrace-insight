# ?? CryptoTrace Insight — Stellar Edition

> *Stellar is the center. Intelligence travels beyond it.*

**CryptoTrace Insight** es una plataforma de inteligencia forense blockchain diseñada para extraer conocimiento analítico de la red Stellar y preparar su propagación hacia otras redes (Ethereum, Avalanche).

## ?? La Visión: Stellar Intelligence Propagation
En lugar de ser un explorador de bloques tradicional, CryptoTrace Insight actúa como un **Sistema Nervioso Forense**. 
* **Stellar es el Sol:** Es el laboratorio central donde extraemos datos de Horizon, construimos grafos con NetworkX y validamos patrones de comportamiento (Fan-out, High Velocity).
* **Las otras redes son planetas:** Exportamos las reglas y firmas analíticas (no los datos) para adaptarlas a las estructuras de otras blockchains.

## ?? Integración Mainnet (Soroban)
El sistema incluye un contrato inteligente desplegado en la red principal de Stellar (Soroban), que permite registrar los hallazgos forenses de forma inmutable.

*   **Contract ID:** `CBUSSMZSOUBSNPCOBULIYNTFFTR6N5UDNLRFU2N4DUVS7JN4AJ25ACLE`
*   **Funciones implementadas:** `register_trace`, `update_trace`, `verify_trace`, `add_tag`, `delete_trace`.
*   **Prueba de despliegue:** [Ver Contrato en Stellar Expert](https://stellar.expert/explorer/public/contract/CBUSSMZSOUBSNPCOBULIYNTFFTR6N5UDNLRFU2N4DUVS7JN4AJ25ACLE)

## ??? Stack Tecnológico
*   **Backend:** Python 3.10+, Stellar SDK, NetworkX, PyVis.
*   **Frontend:** Streamlit (interfaz interactiva con detección de anomalías).
*   **Smart Contract:** Rust, Soroban SDK.
*   **Testing:** Pytest (mocks de Horizon).

## ?? Manual de Uso
1. **Análisis de Red:** Ingresa una cuenta pública de Stellar para generar el grafo interactivo y detectar anomalías (Fan-out, High Velocity).
2. **Reporte IA:** Simulación de integración con LLM para interpretar los grafos.
3. **Registro Mainnet:** Conecta el análisis con el contrato inteligente para certificar el hallazgo en la blockchain.

---
**Video Demo:** https://youtu.be/gut275X4BYc
