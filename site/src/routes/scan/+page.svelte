<script lang="ts">
	import diopscanLogo from '#lib/assets/diopscan.svg';
    import Navbar from '#lib/components/Navbar.svelte';
    import Footer from '#lib/components/Footer.svelte';
</script>

<Navbar />

<main>
    <div class="upload-container">
        <div class="upload-header">
            <h1>New Analysis</h1>
            <p>Upload file(s) to start a new scan</p>
        </div>
        <div class="upload-flex-container">
            <div class="upload-box">
                <div class="upload-box-drag-drop">
                    <span class="material-symbols-outlined">
                        upload
                    </span>
                    <p>Drag and drop your file here</p>
                </div>
                <p>or</p>
                <button class="upload-browse-button">Browse Files</button>
            </div>
            <div class="upload-container-right">
                <div class="upload-progress">
                    <div class="upload-tips">
                        <h3>Tips</h3>
                        <ul>
                            <li>Supported file types: JPG, PNG, DICOM</li>
                            <li>Maximum file size: 10MB</li>
                            <li>Ensure images are clear and well-lit for best results.</li>
                        </ul>
                    </div>
                    <div class="progress-bar"></div>
                </div>
                <button class="upload-button">Start Scan</button>
            </div>
        </div>
    </div>
    <div class="upload-results-container">
        <h2>Previous Results</h2>
        <p>No previous results found.</p>
    </div>
</main>

<Footer />

<style>
    .upload-container,
    .upload-container *,
    .upload-results-container {
        box-sizing: border-box;
    }
    .upload-container {
        display: flex;
        flex-direction: column;
        justify-content: center;
        padding: 2rem;
        width: 100%;
        font-size: 0.8rem;
    }
    .upload-header {
        text-align: left;
        h1 {
            font-size: 2rem;
            font-family: "Roboto Slab", serif;
        }
        p {
            font-size: 1rem;
            color: #aaa;
        }
    }
    .upload-flex-container {
        display: flex;
        gap: 2rem;
        margin-top: 1rem;
        width: 100%;
    }
    .upload-box {
        border: 2px solid #ddd;
        border-radius: 25px;
        flex: 2 1 0;
        min-width: 0;
        display: flex;
        flex-direction: column;
        align-items: center;
        justify-content: center;
        padding: 2rem;
        background-color: #eee;
    }
    .upload-box-drag-drop {
        text-align: center;
        border: 2px dashed #bbb;
        border-radius: 15px;
        background-color: #ddd;
        padding: 1rem;
        width: 70%;
        cursor: pointer;
        span {
            font-size: 3rem;
            color: #555;
        }
    }
    .upload-browse-button {
        padding: 0.5rem 1rem;
        background-color: #ddd;
        border: 1px solid #bbb;
        border-radius: 5px;
        cursor: pointer;
    }
    .upload-container-right {
        flex: 1 1 0;
        min-width: 0;
        display: flex;
        flex-direction: column;
        align-items: center;
        justify-content: center;
    }
    .upload-progress {
        width: 100%;
        border: 2px solid #ddd;
        border-radius: 25px;
        background-color: #eee;
        overflow: hidden;
        margin-bottom: 1rem;
    }
    .upload-tips {
        text-align: left;
        margin-bottom: 1rem;
        h3 {
            font-size: 1rem;
            font-family: "Roboto Slab", serif;
            margin-bottom: 0.5rem;
            text-align: center;
        }
        ul {
            list-style-type: disc;
            padding-left: 1.5rem;
            li {
                margin-bottom: 0.25rem;
                font-size: 0.9rem;
                color: #888;
            }
            li::marker {
                color: var(--text-color);
            }
        }
        padding: 0.5rem;
    }
    .progress-bar {
        width: 0%;
        height: 20px;
        background: var(--diop-gradient);
        transition: width 0.3s;
    }
    .upload-button {
        width: 100%;
        padding: 0.5rem 1rem;
        background: var(--diop-gradient);
        color: white;
        border: none;
        border-radius: 5px;
        cursor: pointer;
    }
    .upload-results-container {
        margin-top: 2rem;
        padding: 1rem;
        background-color: #f9f9f9;
        width: 100%;
    }
    @media (max-width: 736px) {
        .upload-flex-container {
            flex-direction: column;
        }
        .upload-box,
        .upload-container-right {
            flex: none;
            width: 100%;
        }
    }
</style>