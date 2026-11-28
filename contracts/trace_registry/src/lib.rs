#![no_std]
use soroban_sdk::{contract, contractimpl, Env, String};

#[contract]
pub struct TraceRegistry;

#[contractimpl]
impl TraceRegistry {
    pub fn register_trace(env: Env, id: String, hash: String) {
        env.storage().instance().set(&id, &hash);
    }
    pub fn update_trace(env: Env, id: String, new_hash: String) {
        env.storage().instance().set(&id, &new_hash);
    }
    pub fn verify_trace(env: Env, id: String) -> bool {
        env.storage().instance().has(&id)
    }
    pub fn add_tag(env: Env, id: String, tag: String) {
        // Simplificado: Sobrescribimos el valor con la etiqueta para evitar errores de inmutabilidad
        env.storage().instance().set(&id, &tag);
    }
    pub fn delete_trace(env: Env, id: String) {
        env.storage().instance().remove(&id);
    }
}
