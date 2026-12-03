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
        width: 300px;
        height: 200px;
        border: 2px solid #ddd;
        border-radius: 25px;
        flex: 2;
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
        flex: 1;
        display: flex;
        flex-direction: column;
        align-items: center;
        justify-content: center;
    }
    .upload-progress {
        width: 100%;
        height: 20px;
        background-color: #f3f3f3;
        border-radius: 10px;
        overflow: hidden;
        margin-bottom: 1rem;
    }
    .progress-bar {
        width: 0%;
        height: 100%;
        background-color: #4caf50;
        transition: width 0.3s;
    }
    .upload-button {
        padding: 0.5rem 1rem;
        background-color: #4caf50;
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
</style>