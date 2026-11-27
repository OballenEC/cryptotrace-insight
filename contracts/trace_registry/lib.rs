#![no_std]
use soroban_sdk::{contract, contractimpl, Env, String};

#[contract]
pub struct TraceRegistry;

#[contractimpl]
impl TraceRegistry {
    pub fn register_trace(env: Env, trace_id: String, trace_hash: String) {
        env.storage().instance().set(&trace_id, &trace_hash);
    }

    pub fn get_trace(env: Env, trace_id: String) -> String {
        env.storage().instance().get(&trace_id).unwrap_or(String::from_str(&env, "Not found"))
    }
}
