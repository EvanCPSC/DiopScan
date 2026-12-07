<script lang="ts">
	import diopscanLogo from '#lib/assets/diopscan.svg';
    import diopscanHero from '#lib/assets/diopscanhero.png';
    import Navbar from '#lib/components/Navbar.svelte';
    import Footer from '#lib/components/Footer.svelte';
</script>

<Navbar />

<main>
    <div class="hero">
        <div class="hero-left">
            <h1>A new perspective on medical imaging research.</h1>
            <p>Exploring how machine learning can help identify potential signs of cancer in medical images and support a more informed path to clinical review.</p>
        </div>
        <div class="hero-right">
            <img src={diopscanHero} alt="DiopScan Hero" />
        </div>
    </div>
    <div class="technologies">
        <h2>Technologies</h2>
        <div class="cards">
            <div class="card">
                <h3>Machine Learning Model</h3>
                <p>
                    A 
                    <a href="https://developers.google.com/machine-learning/glossary/#convolutional_neural_network" target="_blank">
                        Convolutional Neural Network (CNN)
                    </a>
                    was chosen because it is well-suited for image classification tasks. 
                    CNNs can automatically learn and identify visual patterns and features within images, 
                    making them effective for analyzing medical images and classifying them into different categories.
                </p>
            </div>
            <div class="card">
                <h3>Python Libraries</h3>
                <p>
                    Using Python3 as a backend, we used several libraries:
                </p>
                    <ul>
                        <li>
                            <a href="https://www.tensorflow.org/" target="_blank">
                                TensorFlow
                            </a> for building and training the CNN model.
                        </li>
                        <li>
                            <a href="https://numpy.org/" target="_blank">
                                NumPy
                            </a> for numerical computations and array operations.
                        </li>
                        <li>
                            <a href="https://pandas.pydata.org/" target="_blank">
                                Pandas
                            </a> for data manipulation and analysis.
                        </li>
                        <li>
                            <a href="https://matplotlib.org/" target="_blank">
                                Matplotlib
                            </a> for data visualization and plotting.
                        </li>
                    </ul>
            </div>
            <div class="card">
                <h3>Dataset</h3>
                <p>
                    Our initial dataset is a 
                    <a href="https://dataverse.harvard.edu/dataset.xhtml?persistentId=doi:10.7910/DVN/DBW86T" target="_blank">
                        Havard Dataverse HAM10000
                    </a>,
                    consisting of dermatoscopic sample images, organized an encoded by 
                    <a href="https://www.kaggle.com/datasets/kmader/skin-cancer-mnist-ham10000" target="_blank">
                        K Scott Mader on Kaggle
                    </a>.
                    This dataset contains a large number of high-quality and well-annotated images,
                    making it a good start into identifying different types of cancer in the future.
                </p>
            </div>
        </div>
    </div>
</main>

<Footer />

<style>
    .hero {
        display: flex;
        justify-content: space-between;
        align-items: center;
        padding: 2rem;
        background-color: var(--primary-bg);
    }
    .hero-left {
        flex: 1;
        padding-right: 2rem;
        h1 {
            font-size: 2.2rem;
            font-family: "Roboto Slab", serif;
        }
    }
    .hero-right {
        flex: 1;
        display: flex;
        justify-content: center;
        img {
            max-width: 90%;
            height: auto;
        }
    }
    @media (max-width: 736px) {
        .hero, .cards {
            flex-direction: column;
            align-items: stretch;
        }

        .hero-left {
            padding-right: 0;
        }
    }
    .technologies {
        padding: 2rem;
        padding-bottom: 5rem;
        background-color: white;
        h2 {
            font-size: 1.8rem;
            font-family: "Roboto Slab", serif;
            margin-bottom: 3rem;
        }
    }
    .cards {
        display: flex;
        gap: 1rem;
        width: 90%;
        margin: auto;
    }
    .card {
        flex: 1;
        padding: 1rem;
        background-color: var(--primary-bg);
        border: 1px solid var(--shadow-color);
        border-radius: 8px;
        box-shadow: 0 2px 4px var(--shadow-color);
    }
</style>