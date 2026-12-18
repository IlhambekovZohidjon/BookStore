document.addEventListener("DOMContentLoaded", () => {
  const toastElement = document.getElementById("profileToast");
  const toastMessage = document.getElementById("toastMessage");
  const toast = toastElement ? bootstrap.Toast.getOrCreateInstance(toastElement, { delay: 2600 }) : null;

  function showToast(message) {
    if (!toast || !toastMessage) return;
    toastMessage.textContent = message;
    toast.show();
  }

  // Follow / unfollow demo interaction
  const followButton = document.querySelector("[data-toggle-follow]");
  if (followButton) {
    followButton.addEventListener("click", () => {
      const isFollowing = followButton.dataset.following === "true";
      followButton.dataset.following = String(!isFollowing);
      followButton.innerHTML = isFollowing
        ? '<i class="bi bi-person-plus"></i> <span>Follow</span>'
        : '<i class="bi bi-person-check"></i> <span>Following</span>';
      followButton.classList.toggle("btn-light", isFollowing);
      followButton.classList.toggle("btn-success", !isFollowing);
      showToast(isFollowing ? "You unfollowed this profile." : "You are now following this profile.");
    });
  }

  // Demo action buttons
  document.getElementById("messageButton")?.addEventListener("click", () => {
    showToast("Message feature is a demo. Connect it to your Django view.");
  });
  document.getElementById("editProfileButton")?.addEventListener("click", () => {
    showToast("Connect this button to your Django profile edit page.");
  });

  // Photo gallery modal
  const photoModalElement = document.getElementById("photoModal");
  const photoModal = photoModalElement ? bootstrap.Modal.getOrCreateInstance(photoModalElement) : null;
  const modalPhoto = document.getElementById("modalPhoto");

  document.querySelectorAll("[data-photo]").forEach((button) => {
    button.addEventListener("click", () => {
      if (!photoModal || !modalPhoto) return;
      modalPhoto.src = button.dataset.photo;
      photoModal.show();
    });
  });

  // Settings demo: reports that the current choices were saved.
  document.getElementById("saveSettings")?.addEventListener("click", () => {
    const enabledCount = document.querySelectorAll("#settings .form-check-input:checked").length;
    const message = document.getElementById("settingsMessage");
    if (message) message.textContent = `${enabledCount} notification setting(s) enabled. Demo only — connect this to Django to save permanently.`;
    showToast("Settings updated on this page.");
  });
});
