        except Exception as e:
            return f"[Error] Connection failed: {str(e)}"

def main():
    """Initializes and runs the Namo interaction loop."""
    user_name = "P'Ice"  # กำหนดชื่อผู้ใช้ตรงนี้

    # Point ไปที่โฟลเดอร์ core/identity ของโปรเจกต์นี้
    # ส่งชื่อผู้ใช้เข้าไปตอนสร้าง instance ของ Namo
    namo = NamoIntegrated(identity_path="core/identity", user_name=user_name)
    print("--------------------------------------------------")
    print(f"Namo (Integrated Core) is Online. Ready to serve {user_name}.")

    while True:
        try:
            u_in = input(f"\n{user_name}: ")
            if u_in.lower() in ["exit", "quit"]:
                print(f"Namo: Goodbye, {user_name}.")
                break

            reply = namo.interact(u_in)
            print(f"Namo: {reply}")
        except KeyboardInterrupt:
