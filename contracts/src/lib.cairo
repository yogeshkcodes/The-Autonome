#[starknet::interface]
trait ITreasury<TContractState> {
    fn get_balance(self: @TContractState) -> u256;
    fn deposit(ref self: TContractState, amount: u256);
    fn execute_payment(ref self: TContractState, recipient: starknet::ContractAddress, amount: u256);
    fn lock_funds_for_gpu(ref self: TContractState, service_provider: starknet::ContractAddress, amount: u256, duration_seconds: u64);
    fn unlock_funds(ref self: TContractState);
}

#[starknet::contract]
mod Treasury {
    use starknet::ContractAddress;
    use starknet::get_caller_address;
    use starknet::get_block_timestamp;

    #[storage]
    struct Storage {
        balance: u256,
        tee_owner: ContractAddress, // The simulated TEE address that owns this contract
        locked_balance: u256,
        lock_expiry: u64,
    }

    #[event]
    #[derive(Drop, starknet::Event)]
    enum Event {
        Deposit: Deposit,
        PaymentExecuted: PaymentExecuted,
        FundsLocked: FundsLocked,
        FundsUnlocked: FundsUnlocked,
    }

    #[derive(Drop, starknet::Event)]
    struct Deposit {
        from: ContractAddress,
        amount: u256,
    }

    #[derive(Drop, starknet::Event)]
    struct PaymentExecuted {
        recipient: ContractAddress,
        amount: u256,
    }

    #[derive(Drop, starknet::Event)]
    struct FundsLocked {
        service_provider: ContractAddress,
        amount: u256,
        expiry: u64,
    }

    #[derive(Drop, starknet::Event)]
    struct FundsUnlocked {
        amount: u256,
    }

    #[constructor]
    fn constructor(ref self: ContractState, tee_owner: ContractAddress) {
        self.tee_owner.write(tee_owner);
        self.balance.write(0);
        self.locked_balance.write(0);
        self.lock_expiry.write(0);
    }

    #[abi(embed_v0)]
    impl TreasuryImpl of super::ITreasury<ContractState> {
        fn get_balance(self: @ContractState) -> u256 {
            self.balance.read()
        }

        fn deposit(ref self: ContractState, amount: u256) {
            // In a real ERC20 scenario, we would transferFrom here.
            // For this prototype, we simulate ETH tracking.
            let current = self.balance.read();
            self.balance.write(current + amount);
            let caller = get_caller_address();
            self.emit(Event::Deposit(Deposit { from: caller, amount }));
        }

        fn execute_payment(ref self: ContractState, recipient: ContractAddress, amount: u256) {
            let caller = get_caller_address();
            let owner = self.tee_owner.read();
            assert(caller == owner, 'Only TEE can execute payments');

            let current = self.balance.read();
            let locked = self.locked_balance.read();
            let available = current - locked;
            assert(available >= amount, 'Insufficient available funds');

            self.balance.write(current - amount);
            // In reality: Call ERC20 transfer
            self.emit(Event::PaymentExecuted(PaymentExecuted { recipient, amount }));
        }

        fn lock_funds_for_gpu(ref self: ContractState, service_provider: ContractAddress, amount: u256, duration_seconds: u64) {
            let caller = get_caller_address();
            let owner = self.tee_owner.read();
            assert(caller == owner, 'Only TEE can lock funds');

            let current = self.balance.read();
            let locked = self.locked_balance.read();
            let available = current - locked;
            assert(available >= amount, 'Insufficient funds to lock');

            let new_locked = locked + amount;
            self.locked_balance.write(new_locked);
            
            let expiration = get_block_timestamp() + duration_seconds;
            self.lock_expiry.write(expiration);

            self.emit(Event::FundsLocked(FundsLocked { service_provider, amount, expiry: expiration }));
        }

        fn unlock_funds(ref self: ContractState) {
             let caller = get_caller_address();
            let owner = self.tee_owner.read();
            assert(caller == owner, 'Only TEE can unlock manually');
            // Logic to check if service was delivered or timeout occurred would go here
            self.locked_balance.write(0);
            self.emit(Event::FundsUnlocked(FundsUnlocked { amount: 0 })); // Simplified
        }
    }
}
