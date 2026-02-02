import requests

# URL for manifest file
manifest_file = "https://launchermeta.mojang.com/mc/game/version_manifest.json"

# Get the Response from accessing the Manifest file
res = requests.get(manifest_file)

# Check the resposne is OK
if res.status_code == 200:
    manifest = res.json()

    # Extracting out the latest version and url
    latest_version = manifest["latest"]["release"]
    print("latest version: ", latest_version)

    print("Getting JSON file for selected version")
    versions = manifest["versions"]
    url = ""
    for version in versions:
        if version["id"] == latest_version:
            print("Accessing url for ", latest_version)
            version_res = requests.get(version["url"])

            # check the request was OK
            if version_res.status_code == 200:
                print("Request successful. Saving file in memory")
                version_file = version_res.json()
                print("Accessing the server download url")
                version_server_url = version_file["downloads"]["server"]["url"]
                print(version_server_url)

                # Downloading the file
                try:
                    print("Starting download of file")
                    file_req = requests.get(version_server_url, stream=True, timeout=10)
                    file_req.raise_for_status()
                    with open("server.jar", "wb") as file:
                        for chunk in file_req.iter_content(chunk_size=8192):
                            print("#", end="", flush=True)
                            file.write(chunk)
                    print("\nFile successfully donwloaded")
                except requests.exceptions.HTTPError as e:
                    raise SystemExit(e)
                except requests.exceptions.ConnectionError as e:
                    raise SystemExit(e)
                except FileNotFoundError:
                    print("The file server.jar was not found")
                except PermissionError:
                    print("You do not have permission to access server.jar")
                except IOError:
                    print("A general IO error was encountered. Perhpas the disk is full or the file is corrupted")
                except:
                    print("An unknown error occured")

            else:
                print("There was a problem with the request. Exiting")
                break


else:
    print("There was an issue accessing the manifest file");

print("Server file downloaded. Enjoy")
