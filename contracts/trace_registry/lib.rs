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
        let mut tags: String = env.storage().instance().get(&id).unwrap_or(String::from_str(&env, ""));
        tags = tags + &tag;
        env.storage().instance().set(&id, &tags);
    }
    pub fn delete_trace(env: Env, id: String) {
        env.storage().instance().remove(&id);
    }
}
