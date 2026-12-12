# Smart Plug Local Control with TinyTuya

This is the Python script from my cyber security final paper, *Security and Privacy Risks of Consumer IoT Devices: Testing an Off-the-Shelf Smart Plug*.

`controlplug.py` controls a Tuya-based smart plug over the local Wi-Fi network using the [TinyTuya](https://github.com/jasonacox/tinytuya) library. It skips the Geeni and Tuya apps entirely. Each time you run it, the script reads the plug's current state and flips it: it turns the plug off if it's on, and on if it's off.

The plug I tested was an iHome-branded smart plug. It's made by Tuya and set up through the Geeni app.

## What you need

- A Tuya-based smart plug (Geeni, iHome, Smart Life, Tuya, and many other brands) that you own and have set up in its app
- A computer on the **same Wi-Fi network** as the plug. Most of these plugs only work on 2.4 GHz.
- Python 3
- A free Tuya IoT developer account at [platform.tuya.com](https://platform.tuya.com) with your app account linked. The TinyTuya wizard below walks you through this.

## Setup

1. Install TinyTuya:

   ```bash
   pip install tinytuya
   ```

2. Run the TinyTuya setup wizard in the same folder as `controlplug.py`:

   ```bash
   python -m tinytuya wizard
   ```

   The wizard asks for your Tuya developer API key and secret. It then creates a `devices.json` file with each device's ID, local key, and IP address. The [TinyTuya README](https://github.com/jasonacox/tinytuya#setup-wizard---getting-local-keys) has step-by-step instructions for this part.

3. Make sure your plug's entry in `devices.json` includes its IP address. See `devices.example.json` for the format. If the IP is blank, run `python -m tinytuya scan` to find it.

## Run it

```bash
python controlplug.py
```

The script prints the plug's current status, then toggles it.

**Note:** The script uses the first device in `devices.json` and Tuya protocol version 3.4. If your plug uses a different version (the scan shows it), change `version=3.4` in `controlplug.py`.

## Security note

`devices.json`, `tinytuya.json`, `snapshot.json`, and `tuya-raw.json` contain device keys and API credentials. Anyone with them who is on your network can control your devices, so **never commit them**. The included `.gitignore` keeps them out of the repository.

## Credits

- [TinyTuya](https://github.com/jasonacox/tinytuya) by Jason A. Cox
